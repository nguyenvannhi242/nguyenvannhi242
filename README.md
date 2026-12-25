### Nguyen Van Nhi

AI & Machine Learning Engineer based in Vietnam.
I build LLM agent systems, hybrid search engines, and explainable ML pipelines, mostly in Python.

<samp>
<a href="mailto:nguyenvannhi224@gmail.com">email</a> ·
<a href="https://github.com/nguyenvannhi242?tab=repositories">repositories</a>
</samp>

---

### Selected Work

- **[Enterprise Internal Data Assistant](https://github.com/nguyenvannhi242/K5-Track2-DAY28-NguyenVanNhi-Capstone-Lab)** — Solo 22-container internal data assistant combining a CDC lakehouse (PostgreSQL, Debezium, Kafka, Delta/MinIO, Airflow, 26 ODCS checks) with a LangGraph + FastAPI agent, 2-layer JWT RBAC, LiteLLM gateway, three MCP servers, A2A delegation, network-isolated code sandboxing, and Prometheus/Grafana/Langfuse observability.
- **[AI-Generated C++ Code Detection](https://github.com/nguyenvannhi242/LVTN-Main)** — Undergraduate thesis and research project combining a 10-fold GraphCodeBERT ensemble with a 32-feature LightGBM stylometry model (`α = 0.50`) and SHAP explanations. Reached 95.9% accuracy (0.959 Macro-F1) in-distribution and 88.0% OOD detection at 98.0% human specificity across ~40k files from 10 LLMs after domain adaptation, served with FastAPI, Django, Celery, and PostgreSQL.
- **[DeepSuggest v2.0](https://github.com/nguyenvannhi242/TTTN-DeepSuggest-ElasticSearch)** — Vietnamese e-commerce hybrid search and content-based recommendation engine on Elasticsearch 8.11 (custom Vietnamese BM25 analyzer + HNSW kNN + RRF/linear fusion + optional BGE cross-encoder) with a natural-language price parser immune to hardware specs. Evaluated on 60 Vietnamese queries: 0.877 P@5, 0.914 MRR@5, 100% price compliance, 36ms p50 latency.
- **[DevDocs RAG](https://github.com/nguyenvannhi242/Retrieval-Augmented-Generation)** — Local bilingual (VI/EN) RAG system for FastAPI documentation using BGE-small embeddings, ChromaDB, and Ollama (`gemma2:2b`) with `[S1]` citation validation and refusal guardrails (85.7% Recall@5, 90.0% out-of-scope refusal, sub-1s local GPU latency).

### Systems Architecture Labs

A 28-day hands-on track covering data pipelines, model serving, agent security, evaluation, SRE, and FinOps.

<details>
<summary>Browse 18 public lab repositories</summary>
<br />

- **Data & Lakehouse:** [Data Ingestion](https://github.com/nguyenvannhi242/K5-L3A-DAY06-NguyenVanNhi-2A202603697-DataIngestion) · [Data Pipelines](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY18-NguyenVanNhi-2A202603697-Data-Pipelines) · [Lakehouse AI Data](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY19-NguyenVanNhi-2A202603697-Lakehouse-AI-Data) · [Quality & Governance](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY20-NguyenVanNhi-2A202603697-Quality-Governance) · [Vector & Feature Memory](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY21-NguyenVanNhi-2A202603697-VectorFeatureMemory)
- **Serving & Infra:** [Cloud Deployment](https://github.com/nguyenvannhi242/K5-L3-Track2-DAY16-NguyenVanNhi-2A202603697-CloudDeployment4AI) · [GPU Platform](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY17-NguyenVanNhi-2A202603697-GPU-Platform) · [Model Serving](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY22-NguyenVanNhi-Model-Serving)
- **Agents & Security:** [ReAct Loop Agent](https://github.com/nguyenvannhi242/K5-L3A-DAY04-NguyenVanNhi-2A202603697-ReactLoopAgent) · [Retrieval & Context](https://github.com/nguyenvannhi242/K5-L3A-DAY07-2A202603697-NguyenVanNhi-RetrievalContext) · [Guardrails & HITL](https://github.com/nguyenvannhi242/K5-L3A-DAY11-NguyenVanNhi-2A202603697-Guardrails-HITL-Responsible-AI) · [Gateway, MCP & A2A](https://github.com/nguyenvannhi242/K5-Track2-Day23-2A202603697-NguyenVanNhi-Gateway-MCP-A2A) · [Agent Sandboxing](https://github.com/nguyenvannhi242/K5-L3L4-Track2-Day24-NguyenVanNhi-2A202603697-Agent-Sandboxing-Safe-Execution)
- **Eval, SRE & FinOps:** [Evaluation & Failure Analysis](https://github.com/nguyenvannhi242/K5-L3A-DAY09-NguyenVanNhi-2A202603697-EvaluationandFailureAnalysis) · [Benchmark & Observability](https://github.com/nguyenvannhi242/K5-L3A-DAY14-NguyenVanNhi-2A202603697-Deployment-Benchmark-Observability) · [AI SRE](https://github.com/nguyenvannhi242/K5-L3L4-Track2-Day25-NguyenVanNhi-2A202603697-Site-Reliability-Engineering-for-AI) · [LLMOps & AgentOps](https://github.com/nguyenvannhi242/K5-Track2-DAY26-NguyenVanNhi-2A202603697-LLMOps-AgentOps-Release-Observability) · [FinOps for Agents](https://github.com/nguyenvannhi242/K5-L3L4-Track2-Day27-NguyenVanNhi-2A202603697-FinOps-Unit-Economics-For-Agents)

</details>

### Stack

- **ML & LLM:** Python, PyTorch, Hugging Face, LangGraph, LangChain, LiteLLM, MCP/A2A, Ollama, LightGBM, SHAP
- **Search & Data:** Elasticsearch, Qdrant, ChromaDB, Kafka, Debezium, Delta Lake, MinIO, Airflow, PostgreSQL
- **Backend & Ops:** FastAPI, Django, Docker, Celery, Redis, Open Policy Agent
- **Observability:** Prometheus, Grafana, Langfuse, OpenTelemetry
