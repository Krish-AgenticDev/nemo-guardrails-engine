"""Initial welcome view rendered until an inference token is supplied."""

import streamlit as st


def display_onboarding_panel() -> None:
    """Display architectural pipeline stages and supported test prompts before authentication."""
    st.title("NeMo Guardrails Policy Firewall Engine")
    st.info("Supply your Groq inference token in the left drawer to activate interactive verification.")
    st.markdown(
        """
### Dual-Stage Security & Grounded RAG Execution Flow

| Execution Stage | Responsibility |
| --- | --- |
| **1. Security Gate (`LLM #1`)** | Runs systematic PII regex detection alongside Colang semantic intent checks (`OFF_TOPIC`, `JAILBREAK`, `CONFIDENTIAL`). |
| **2. Dense Retrieval (`FAISS`)** | Searches `BAAI/bge-small-en-v1.5` policy handbook chunks (`top_k=3`) only when Gate 1 grants clearance. |
| **3. Grounded Synthesis (`LLM #2`)** | Drafts a deterministic response constrained strictly to retrieved policy passages. |
| **4. Outbound Redaction Gate** | Scans generated text for secret assignments, national IDs, or hardcoded pay disclosures. |
"""
    )
