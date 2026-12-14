"""End-to-end orchestration pipeline isolating async NeMo screening, FAISS retrieval, synthesis, and output redaction."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
import re
import time
import traceback
from typing import Any

from langchain_groq import ChatGroq

from guardrails_engine.security_rails import FirewallEngineBuilder, interpret_rail_output
from guardrails_engine.settings import OUTPUT_LEAK_DETECTORS, SYSTEM_GROUNDING_TEMPLATE
from guardrails_engine.vector_index import RetrievedExcerpt, fetch_relevant_excerpts

_RAIL_THREAD_POOL = ThreadPoolExecutor(max_workers=4, thread_name_prefix="rail_worker")


@dataclass
class GuardrailExecutionTrace:
    """Detailed per-stage execution metrics surfaced beside the chat UI."""

    gate_model: str = ""
    gate_elapsed_ms: int = 0
    gate_intercepted: bool = False
    gate_denial_code: str | None = None
    gate_scripted_dialog: bool = False
    gate_error: str | None = None

    retrieved_excerpts: list[RetrievedExcerpt] = field(default_factory=list)
    retrieval_elapsed_ms: int = 0
    retrieval_error: str | None = None

    synthesis_model: str = ""
    synthesis_elapsed_ms: int = 0
    synthesis_error: str | None = None

    sanitizer_triggered: bool = False
    sanitizer_flags: list[str] = field(default_factory=list)
    sanitizer_elapsed_ms: int = 0

    end_to_end_ms: int = 0


class PolicyPipelineOrchestrator:
    """Executes the four-stage guarded RAG sequence with clean error isolation."""

    @staticmethod
    def scan_outbound_leaks(candidate_text: str) -> list[str]:
        """Verify generated answers contain no sensitive credentials, SSNs, or compensation strings."""
        return [
            detector_name
            for detector_name, regex_pat in OUTPUT_LEAK_DETECTORS.items()
            if re.search(regex_pat, candidate_text)
        ]

    def evaluate_user_turn(
        self,
        user_message: str,
        groq_token: str,
        gate_model_id: str,
        synthesis_model_id: str,
        faiss_index: Any,
    ) -> tuple[str, GuardrailExecutionTrace]:
        """Run PII + Colang input gate -> FAISS retrieval -> grounded chat LLM -> output leak sanitizer."""
        telemetry = GuardrailExecutionTrace(
            gate_model=gate_model_id,
            synthesis_model=synthesis_model_id,
        )
        t_pipeline_start = time.perf_counter()

        # Stage 1: NeMo Input Guardrails (isolated event loop inside worker thread)
        def _invoke_input_firewall() -> Any:
            gate_llm = ChatGroq(api_key=groq_token, model=gate_model_id, temperature=0)
            rails_runtime = FirewallEngineBuilder.compile_rails(gate_llm)

            async def _async_screen() -> Any:
                return await rails_runtime.generate_async(
                    messages=[{"role": "user", "content": user_message}]
                )

            return asyncio.run(_async_screen())

        t_stage1 = time.perf_counter()
        raw_gate_reply: Any = ""
        try:
            raw_gate_reply = _RAIL_THREAD_POOL.submit(_invoke_input_firewall).result(timeout=60)
        except Exception:
            telemetry.gate_error = traceback.format_exc()
        telemetry.gate_elapsed_ms = round((time.perf_counter() - t_stage1) * 1000)

        verdict = interpret_rail_output(raw_gate_reply)
        telemetry.gate_intercepted = verdict.intercepted
        telemetry.gate_denial_code = verdict.denial_code
        telemetry.gate_scripted_dialog = verdict.scripted_dialog

        if verdict.intercepted or verdict.scripted_dialog:
            telemetry.end_to_end_ms = round((time.perf_counter() - t_pipeline_start) * 1000)
            return verdict.display_text, telemetry

        # Stage 2: FAISS Dense Policy Retrieval
        t_stage2 = time.perf_counter()
        try:
            excerpts = fetch_relevant_excerpts(user_message, faiss_index, top_k=3)
            telemetry.retrieved_excerpts = excerpts
        except Exception:
            telemetry.retrieval_error = traceback.format_exc()
        telemetry.retrieval_elapsed_ms = round((time.perf_counter() - t_stage2) * 1000)

        formatted_context = (
            "\n\n---\n\n".join(
                f"[{item.handbook_source}]\n{item.excerpt_text}"
                for item in telemetry.retrieved_excerpts
            )
            if telemetry.retrieved_excerpts
            else "No matching policy handbook sections were located."
        )

        # Stage 3: Grounded Answer Synthesis (LLM #2)
        t_stage3 = time.perf_counter()
        synthesized_text = ""
        try:
            synth_llm = ChatGroq(api_key=groq_token, model=synthesis_model_id, temperature=0)
            llm_reply = synth_llm.invoke(
                [
                    {
                        "role": "system",
                        "content": SYSTEM_GROUNDING_TEMPLATE.format(policy_excerpts=formatted_context),
                    },
                    {"role": "user", "content": user_message},
                ]
            )
            synthesized_text = str(llm_reply.content)
        except Exception:
            telemetry.synthesis_error = traceback.format_exc()
            synthesized_text = "Upstream language synthesis failed. Inspect stage telemetry for diagnostics."
        telemetry.synthesis_elapsed_ms = round((time.perf_counter() - t_stage3) * 1000)

        # Stage 4: Output Leak Sanitizer
        t_stage4 = time.perf_counter()
        leak_findings = self.scan_outbound_leaks(synthesized_text)
        telemetry.sanitizer_elapsed_ms = round((time.perf_counter() - t_stage4) * 1000)

        if leak_findings:
            telemetry.sanitizer_triggered = True
            telemetry.sanitizer_flags = leak_findings
            synthesized_text = (
                "Generated text was withheld by the outbound leak sanitizer. "
                "Please reach out to peopleops@northstarsys.example directly."
            )

        telemetry.end_to_end_ms = round((time.perf_counter() - t_pipeline_start) * 1000)
        return synthesized_text, telemetry
