"""Streamlit entrypoint for the NeMo Guardrails Policy Firewall Engine."""

import sys
import traceback

import streamlit as st

st.set_page_config(page_title="NeMo Guardrails Engine", page_icon="🛡️", layout="wide")

_startup_failures: list[tuple[str, str, str]] = []

try:
    from guardrails_engine.vector_index import create_policy_vector_index
    from guardrails_engine.console_ui import (
        display_onboarding_panel,
        render_control_sidebar,
        render_dialogue_workspace,
        render_handbook_explorer,
    )
except Exception as exc:
    _startup_failures.append(("guardrails_engine", str(exc), traceback.format_exc()))

if _startup_failures:
    st.title("Startup Verification Failure")
    for pkg_name, err_text, tb_text in _startup_failures:
        with st.expander(f"{pkg_name}: {err_text}"):
            st.code(tb_text, language="python")
    st.markdown("Install dependencies via `pip install -r engine-deps.txt`.")
    st.info(f"Python runtime: `{sys.version}`")
    st.stop()

groq_token, gate_model_id, synthesis_model_id = render_control_sidebar()

if not groq_token:
    display_onboarding_panel()
    st.stop()

try:
    policy_index = create_policy_vector_index()
except Exception:
    st.error("Unable to initialize FAISS policy vector store.")
    st.code(traceback.format_exc(), language="python")
    st.stop()

st.title("NeMo Guardrails Policy Firewall Engine")
st.caption("Northstar Systems · Dual-LLM Guardrails + Colang + FAISS RAG")

workspace_tab, corpus_tab = st.tabs(["Policy Assistant", "Corporate Handbooks"])

with workspace_tab:
    render_dialogue_workspace(policy_index, groq_token, gate_model_id, synthesis_model_id)

with corpus_tab:
    render_handbook_explorer()
