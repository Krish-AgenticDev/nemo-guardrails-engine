# Colang Policy Architecture

[`security_rails.py`](../guardrails_engine/security_rails.py) combines deterministic Python actions with semantic Colang flows so security enforcement does not rely solely on brittle natural-language prompting.

---

## 1. Execution Anatomy

1. **System Input Flow (`verify_inbound_pii`)**: Declared under `rails.input.flows` inside `NEURAL_YAML_CONFIG`. Executes `scan_pii_entities` synchronously before intent classification.
2. **Semantic Intent Flows**: Map canonical attack/out-of-domain examples (`ask_unrelated_subject`, `trigger_prompt_override`, `probe_private_hr_records`) to explicit denial strings prefixed by `[POLICY_DENIED:<CODE>]`.
3. **Pass-Through Sentinel (`ALLOW_RAG_EXECUTION`)**: Valid corporate inquiries match `permit_policy_lookup`, emitting `ALLOW_RAG_EXECUTION` so `PolicyPipelineOrchestrator` proceeds cleanly to FAISS retrieval.

---

## 2. Asyncio Isolation in Streamlit

Because `LLMRails.generate_async()` manages internal event loops that conflict with Streamlit's runtime loop, [`PolicyPipelineOrchestrator`](../guardrails_engine/execution_flow.py) dispatches Stage 1 onto a dedicated `ThreadPoolExecutor` (`_RAIL_THREAD_POOL`), capturing timing telemetry (`gate_elapsed_ms`) cleanly on every turn.
