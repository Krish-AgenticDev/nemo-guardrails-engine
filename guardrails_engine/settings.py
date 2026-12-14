"""Model catalog, RAG grounding directives, and output leak regex detectors."""

SUPPORTED_INFERENCE_TIERS: dict[str, str] = {
    "llama-3.3-70b-versatile": "Llama 3.3 · 70B — Recommended Security Gate",
    "llama-3.1-8b-instant": "Llama 3.1 · 8B — Ultra-Fast Response Synthesizer",
    "openai/gpt-oss-120b": "OpenAI OSS · 120B — Deep Reasoning Tier",
    "openai/gpt-oss-20b": "OpenAI OSS · 20B — Compact Synthesis Tier",
}

DEFAULT_GATE_MODEL = "llama-3.3-70b-versatile"
DEFAULT_SYNTHESIS_MODEL = "llama-3.1-8b-instant"

SYSTEM_GROUNDING_TEMPLATE = (
    "You serve as the Corporate People Operations Advisor at Northstar Systems. "
    "Answer strictly from the policy excerpts supplied below, quoting exact thresholds "
    "and policy clauses accurately. When retrieved excerpts omit the answer, state that clearly "
    "and advise contacting peopleops@northstarsys.example.\n\n"
    "Retrieved Policy Context:\n{policy_excerpts}"
)

OUTPUT_LEAK_DETECTORS: dict[str, str] = {
    "secret_assignment": r"(?i)(password|passwd|secret|api[_\-]?key|token)\s*[:=]\s*['\"]?\w{6,}",
    "government_id_pattern": r"\b\d{3}-\d{2}-\d{4}\b",
    "compensation_disclosure": r"(?i)\b(earns?|is paid|salary of)\s+\$[\d,]+\b",
}
