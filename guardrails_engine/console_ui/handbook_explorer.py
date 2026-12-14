"""Browseable inspector displaying indexed corporate handbooks inside Streamlit."""

import streamlit as st

from guardrails_engine.knowledge_corpus import CORPORATE_HANDBOOKS


def render_handbook_explorer() -> None:
    """Render expandable views for each Northstar Systems corporate policy document."""
    st.divider()
    st.subheader("Indexed Policy Corpus — Northstar Systems")
    st.caption(
        f"{len(CORPORATE_HANDBOOKS)} source handbooks · 500-char recursive splits · "
        "BAAI/bge-small-en-v1.5 embeddings in FAISS"
    )
    st.divider()

    for doc_entry in CORPORATE_HANDBOOKS:
        with st.expander(doc_entry["handbook_title"]):
            st.text(doc_entry["body_text"])
