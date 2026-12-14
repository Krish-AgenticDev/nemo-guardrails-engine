"""Local FAISS vector store builder and dense similarity retriever backed by FastEmbed BGE."""

from dataclasses import dataclass

from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
import streamlit as st

from guardrails_engine.knowledge_corpus import CORPORATE_HANDBOOKS

DENSE_EMBED_MODEL = "BAAI/bge-small-en-v1.5"
SEGMENT_MAX_CHARS = 500
SEGMENT_OVERLAP_CHARS = 100


@dataclass(frozen=True)
class RetrievedExcerpt:
    """Single policy excerpt ranked by FAISS similarity."""

    handbook_source: str
    excerpt_text: str
    similarity_score: float


def _prepare_handbook_segments() -> list:
    segmenter = RecursiveCharacterTextSplitter(
        chunk_size=SEGMENT_MAX_CHARS,
        chunk_overlap=SEGMENT_OVERLAP_CHARS,
    )
    corpus_nodes: list = []
    for handbook in CORPORATE_HANDBOOKS:
        slices = segmenter.create_documents(
            texts=[handbook["body_text"]],
            metadatas=[{"handbook_title": handbook["handbook_title"]}],
        )
        corpus_nodes.extend(slices)
    return corpus_nodes


@st.cache_resource(show_spinner="Indexing corporate policy handbooks in FAISS...")
def create_policy_vector_index() -> FAISS:
    """Build and cache an in-memory FAISS index over the Northstar policy handbooks."""
    embed_backend = FastEmbedEmbeddings(model_name=DENSE_EMBED_MODEL)
    documents = _prepare_handbook_segments()
    return FAISS.from_documents(documents=documents, embedding=embed_backend)


def fetch_relevant_excerpts(
    user_query: str,
    faiss_index: FAISS,
    top_k: int = 3,
) -> list[RetrievedExcerpt]:
    """Query FAISS with relevance scoring and return structured top-k policy excerpts."""
    scored_hits = faiss_index.similarity_search_with_relevance_scores(user_query, k=top_k)
    return [
        RetrievedExcerpt(
            handbook_source=str(doc_item.metadata.get("handbook_title", "Policy Handbook")),
            excerpt_text=doc_item.page_content,
            similarity_score=round(float(rel_score), 3),
        )
        for doc_item, rel_score in scored_hits
    ]
