"""Sidebar configuration drawer capturing BYOK credentials and dual-model selection."""

import sys

import streamlit as st

from guardrails_engine.settings import (
    DEFAULT_GATE_MODEL,
    DEFAULT_SYNTHESIS_MODEL,
    SUPPORTED_INFERENCE_TIERS,
)


def render_control_sidebar() -> tuple[str, str, str]:
    """Render sidebar controls and return `(groq_token, gate_model_id, synthesis_model_id)`."""
    model_ids = list(SUPPORTED_INFERENCE_TIERS.keys())

    with st.sidebar:
        st.title("NeMo Guardrails Engine")
        st.caption("Northstar Systems · Semantic Policy Firewall")
        st.divider()

        st.subheader("Session Authentication")
        st.caption("Credentials stay strictly inside temporary session memory.")
        groq_token = st.text_input(
            "Groq Inference Key",
            type="password",
            placeholder="gsk_...",
        )

        if groq_token:
            st.success("Inference token active")
        else:
            st.info("Enter a Groq key to unlock live prompts.")

        st.divider()
        st.subheader("Dual-Model Topology")
        gate_model_id = st.selectbox(
            "Stage 1 · Security Gate Model",
            options=model_ids,
            index=model_ids.index(DEFAULT_GATE_MODEL),
            format_func=lambda key: SUPPORTED_INFERENCE_TIERS[key],
        )
        synthesis_model_id = st.selectbox(
            "Stage 3 · RAG Synthesis Model",
            options=model_ids,
            index=model_ids.index(DEFAULT_SYNTHESIS_MODEL),
            format_func=lambda key: SUPPORTED_INFERENCE_TIERS[key],
        )

        if gate_model_id == "llama-3.1-8b-instant":
            st.warning("Compact 8B models may miss multi-turn adversarial overrides; 70B+ is advised for Gate 1.")

        st.divider()
        st.caption(f"Runtime: Python {sys.version.split()[0]}")

    return groq_token, gate_model_id, synthesis_model_id
