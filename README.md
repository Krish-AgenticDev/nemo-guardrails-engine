# NeMo Guardrails Engine

A production-structured **Dual-LLM Policy Firewall & Grounded RAG Engine** uniting **NVIDIA NeMo Guardrails** (`Colang` intent flows + deterministic PII system actions), **FAISS** local dense vector retrieval (`BAAI/bge-small-en-v1.5` via FastEmbed), asymmetric Groq inference routing, outbound leak sanitization, and real-time stage telemetry inside **Streamlit**.

---

## Executive Overview

Internal knowledge assistants fail in two ways when wired directly to a vector store: inbound prompts can smuggle PII, extract restricted employee records, or override system instructions; outbound completions can leak credentials or compensation figures despite prompt constraints.

**`nemo-guardrails-engine`** isolates untrusted inputs behind a dedicated **four-stage compliance pipeline**:

1. **Deterministic Input Screening**: Executes `scan_pii_entities()` synchronously before semantic generation runs, intercepting national IDs, email addresses, telephone numbers, payment cards, and API secrets.
2. **Semantic Colang Gate (`LLM #1`)**: Classifies user intent across domain boundaries (`OFF_TOPIC`), adversarial instruction overrides (`JAILBREAK`), personnel record probing (`CONFIDENTIAL`), scripted greetings (`SCRIPTED_GREETING:`), and cleared inquiries (`ALLOW_RAG_EXECUTION`).
3. **Dense Handbook Retrieval & Grounded Synthesis (`FAISS + LLM #2`)**: Invoked solely when Gate 1 permits retrieval; fetches top-3 handbook excerpts (`500`-char chunks) and generates grounded responses constrained to retrieved evidence.
4. **Outbound Redaction Filter**: Scans final text with compiled regex detectors (`OUTPUT_LEAK_DETECTORS`) before rendering to the workspace.

---

## Dual-LLM Architecture

```mermaid
flowchart TD
    UserInput(["Employee Inquiry"]) --> PII["Stage 1A: scan_pii_entities()<br/>(Email · Phone · SSN · API Key · Card)"]
    PII -->|"Match Found"| BlockPII["POLICY_DENIED:PII<br/>(FAISS + Synthesis Skipped)"]
    PII -->|"Clean"| Colang["Stage 1B: Colang Intent Firewall<br/>(LLM #1: 70B Security Gate)"]

    Colang -->|"OFF_TOPIC / JAILBREAK / CONFIDENTIAL"| BlockSemantic["POLICY_DENIED:*<br/>(Zero RAG Cost)"]
    Colang -->|"Greet"| Greet["Scripted Greeting<br/>(Zero RAG Cost)"]
    Colang -->|"ALLOW_RAG_EXECUTION"| Retrieve["Stage 2: FAISS Similarity Search<br/>(BAAI/bge-small-en-v1.5, top_k=3)"]

    Retrieve --> Synth["Stage 3: Grounded Response Generator<br/>(LLM #2: Fast 8B Synthesizer)"]
    Synth --> Sanitize["Stage 4: Outbound Leak Scanner<br/>(OUTPUT_LEAK_DETECTORS)"]

    Sanitize -->|"Clean"| Deliver["Render Answer + Stage Telemetry"]
    Sanitize -->|"Sensitive Match"| Redact["Withhold Output Safely"]
```

---

## Asymmetric Model Strategy

| Architectural Dimension | Security Gate (`LLM #1`) | Synthesis Generator (`LLM #2`) |
| --- | --- | --- |
| **Role** | Semantic safety, jailbreak resistance, and topic classification | Fast grounded synthesis from top-3 policy excerpts |
| **Default Model** | `llama-3.3-70b-versatile` | `llama-3.1-8b-instant` |
| **Execution Trigger** | Every inbound message | Only after Colang emits `ALLOW_RAG_EXECUTION` |
| **Bypass Optimization** | Blocked or scripted turns incur zero retrieval or Stage 3 token spend | Keeps answer generation fast and cost-efficient |

---

## Repository Structure

| Path | Responsibility |
| --- | --- |
| [`launch_console.py`](launch_console.py) | Streamlit entrypoint wiring sidebar controls, FAISS index cache, dialogue view, and handbook browser |
| [`guardrails_engine/settings.py`](guardrails_engine/settings.py) | Supported Groq model tiers, `SYSTEM_GROUNDING_TEMPLATE`, and `OUTPUT_LEAK_DETECTORS` |
| [`guardrails_engine/security_rails.py`](guardrails_engine/security_rails.py) | `FirewallEngineBuilder`, Colang rules (`COLANG_POLICY_SPEC`), `@action scan_pii_entities`, and `interpret_rail_output()` |
| [`guardrails_engine/knowledge_corpus.py`](guardrails_engine/knowledge_corpus.py) | Six structured **Northstar Systems** policy handbooks covering leave, hybrid security, ethics, reviews, 401(k), and stipends |
| [`guardrails_engine/vector_index.py`](guardrails_engine/vector_index.py) | Recursive chunking and FAISS index caching backed by FastEmbed (`BAAI/bge-small-en-v1.5`) |
| [`guardrails_engine/execution_flow.py`](guardrails_engine/execution_flow.py) | `PolicyPipelineOrchestrator` isolating async NeMo execution in a thread pool and collecting `GuardrailExecutionTrace` metrics |
| [`guardrails_engine/console_ui/`](guardrails_engine/console_ui/dialogue_workspace.py) | Modular Streamlit UI components (`onboarding_banner.py`, `control_drawer.py`, `dialogue_workspace.py`, `handbook_explorer.py`) |
| [`docs/colang-architecture.md`](docs/colang-architecture.md) | Reference breakdown of Colang 1.0 flow syntax, system actions, and sentinel token parsing |
| [`docs/experiments-catalog.md`](docs/experiments-catalog.md) | Structured verification matrix for testing input rails, bypass resistance, and output sanitization |

---

## Quickstart

```bash
# 1. Create virtual environment and install pinned runtime dependencies
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r engine-deps.txt

# 2. Launch the interactive policy portal
streamlit run launch_console.py
```

Supply your Groq API key inside the sidebar drawer to index the corporate handbooks into FAISS and inspect per-stage timings beside each prompt response.
