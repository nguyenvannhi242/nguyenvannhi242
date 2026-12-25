<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg?v=2" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg?v=2" />
    <img alt="Nguyen Van Nhi — AI Systems & Production ML Engineer" src="./assets/hero-dark.svg?v=2" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="mailto:nguyenvannhi224@gmail.com">
    <img src="https://img.shields.io/badge/Email-nguyenvannhi224%40gmail.com-0F172A?style=flat-square&logo=gmail&logoColor=38BDF8" alt="Email" />
  </a>
  <a href="#featured-systems">
    <img src="https://img.shields.io/badge/Flagship-4_Production_Systems-0F172A?style=flat-square&logo=github&logoColor=A5B4FC" alt="Flagship Systems" />
  </a>
  <a href="#production-ai-engineering-track">
    <img src="https://img.shields.io/badge/Track-28--Day_AI_Systems_Labs-0F172A?style=flat-square&logo=bookstack&logoColor=34D399" alt="28-Day AI Systems Track" />
  </a>
</p>

---

### Overview

I design and ship **end-to-end AI systems built for production reliability** — from CDC lakehouse pipelines and hybrid search engines to multi-agent platforms with policy enforcement, sandboxing, and full SRE observability.

> **Engineering focus:** Measurable retrieval & model quality (`nDCG`, `MRR`, `Macro-F1`, `OOD TNR`), security-by-default agent execution (`JWT RBAC`, `MCP`, `OPA`, isolated sandboxes), and reproducible evaluation harnesses instead of prototype-only notebooks.

---

### Featured Systems

<table>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/nguyenvannhi242/K5-Track2-DAY28-NguyenVanNhi-Capstone-Lab">Enterprise Internal Data Assistant</a></h4>
      <sub><b>Solo End-to-End AI Platform · 22-Container Stack</b></sub>
      <br /><br />
      <ul>
        <li><b>CDC Lakehouse:</b> <code>PostgreSQL → Debezium → Kafka (KRaft) → Bronze/Silver/Gold</code> on Delta/MinIO + Airflow with <b>26 ODCS quality checks</b>.</li>
        <li><b>Secure Agent Runtime:</b> <code>FastAPI + LangGraph</code> (PostgresSaver, HITL, 2-layer JWT RBAC), <code>LiteLLM</code> gateway, 3 JWT-verified <code>MCP</code> servers, <code>A2A</code> research agent, and network-isolated <code>sandbox-runner</code>.</li>
        <li><b>Observability:</b> <code>Prometheus</code> (10/10 targets, 8 SLO rules), <code>Grafana</code> (15 panels), <code>Langfuse v3</code> + ClickHouse/Redis.</li>
      </ul>
      <code>LangGraph</code> <code>MCP/A2A</code> <code>LiteLLM</code> <code>Kafka</code> <code>Delta Lake</code> <code>Qdrant</code> <code>Prometheus</code> <code>Langfuse</code>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/nguyenvannhi242/LVTN-Main">Explainable AI C++ Code Detection</a></h4>
      <sub><b>Undergraduate Thesis &amp; Scientific Research · Hybrid DL + XAI</b></sub>
      <br /><br />
      <ul>
        <li><b>Hybrid Architecture:</b> 10-Fold LOGO <code>GraphCodeBERT</code> ensemble fused with a 32-feature stylometry/OOP <code>LightGBM</code> branch (optimal routing <code>α = 0.50</code>) + <code>SHAP</code> evidence reports.</li>
        <li><b>Verified Benchmarks:</b> <b>95.90% Accuracy / 0.9590 Macro-F1</b> (ID Basic + OOP C++). After domain adaptation across ~40k files from 10 LLMs (CodeMirage): <b>88.01% OOD C++ detection</b> at <b>98.00% Human TNR</b>.</li>
        <li><b>MLOps Stack:</b> <code>FastAPI</code> SSE serving, <code>Django 5</code> dashboard, <code>Celery</code>, <code>Redis/Redpanda</code>, <code>PostgreSQL 16</code>, <code>DagsHub S3</code>.</li>
      </ul>
      <code>PyTorch</code> <code>GraphCodeBERT</code> <code>LightGBM</code> <code>SHAP</code> <code>FastAPI</code> <code>Django</code> <code>Docker</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/nguyenvannhi242/TTTN-DeepSuggest-ElasticSearch">DeepSuggest v2.0 — Hybrid Search &amp; RecSys</a></h4>
      <sub><b>Vietnamese E-Commerce Search Engine · Elasticsearch 8.11</b></sub>
      <br /><br />
      <ul>
        <li><b>True Hybrid Search:</b> Custom Vietnamese <code>BM25</code> analyzer (asciifolding + tech synonyms) + <code>HNSW kNN</code> dense retrieval, fused via <b>RRF / Weighted Linear</b> + optional <code>BGE-reranker-v2-m3</code> &amp; MMR recommendations.</li>
        <li><b>NLP Price Parser:</b> 4-tier Vietnamese price-range extraction immune to hardware specs (<code>iPhone 15</code>, <code>RTX 4060</code>, <code>65W</code>) + semantic-only MD5 embedding cache.</li>
        <li><b>IR Ablation (60 queries):</b> <b>P@5 0.8767</b>, <b>MRR@5 0.9139</b>, <b>100% Price Compliance</b>, <b>36.2ms p50</b>, <b>50%</b> reduction in vector collapse.</li>
      </ul>
      <code>Elasticsearch 8</code> <code>FastAPI</code> <code>PhoBERT</code> <code>PyTorch</code> <code>RRF</code> <code>Cross-Encoder</code> <code>Docker</code>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/nguyenvannhi242/Retrieval-Augmented-Generation">DevDocs RAG — Grounded Technical Q&amp;A</a></h4>
      <sub><b>Bilingual (VI/EN) Citation-Grounded Local RAG</b></sub>
      <br /><br />
      <ul>
        <li><b>Pipeline:</b> Markdown-aware chunking (<code>chunk_size=750</code>), <code>BGE-small-en-v1.5</code> embeddings on <code>ChromaDB</code>, local <code>Ollama (gemma2:2b)</code> inference for full data privacy.</li>
        <li><b>Reliability Guardrails:</b> Inline <code>[S1]</code> citation validation, strict out-of-scope refusal policy, and real-time latency telemetry.</li>
        <li><b>Measured Quality:</b> <b>85.67% Recall@5</b>, <b>90.0% out-of-scope refusal</b>, deterministic <code>T=0.0</code> outputs, and <b>sub-1s</b> local GPU latency.</li>
      </ul>
      <code>LangChain</code> <code>ChromaDB</code> <code>BGE</code> <code>Ollama</code> <code>FastAPI</code> <code>Streamlit</code> <code>Docker</code>
    </td>
  </tr>
</table>

---

### Production AI Engineering Track

Hands-on systems architecture & lab implementations covering the full lifecycle of enterprise AI platforms:

| Engineering Pillar | Core Topics Implemented |
| :--- | :--- |
| **Data, Lakehouse & Memory** | CDC streaming, Medallion Lakehouse (Delta/MinIO), ODCS data contracts & lineage, Vector & Feature Memory |
| **Inference & Model Serving** | Cloud AI deployment, GPU platform sizing, KV-cache & prompt ordering, quantization quality gates, open-loop latency knee |
| **Agent Protocols & Security** | ReAct & tool-calling loops, Guardrails & HITL, MCP & A2A gateways, container sandboxing & OPA policy enforcement |
| **Evaluation, SRE & FinOps** | Failure analysis & eval harnesses, AI SRE SLOs, LLMOps/AgentOps release observability, FinOps & agent unit economics |

<details>
<summary><b>Explore the 20+ public architecture lab repositories</b></summary>
<br />

- **Data & Lakehouse:** [Data Ingestion](https://github.com/nguyenvannhi242/K5-L3A-DAY06-NguyenVanNhi-2A202603697-DataIngestion) · [Data Pipelines](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY18-NguyenVanNhi-2A202603697-Data-Pipelines) · [Lakehouse AI Data](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY19-NguyenVanNhi-2A202603697-Lakehouse-AI-Data) · [Quality & Governance](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY20-NguyenVanNhi-2A202603697-Quality-Governance) · [Vector & Feature Memory](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY21-NguyenVanNhi-2A202603697-VectorFeatureMemory)
- **Serving & Infra:** [Cloud Deployment](https://github.com/nguyenvannhi242/K5-L3-Track2-DAY16-NguyenVanNhi-2A202603697-CloudDeployment4AI) · [GPU Platform](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY17-NguyenVanNhi-2A202603697-GPU-Platform) · [Model Serving](https://github.com/nguyenvannhi242/K5-L3L4-Track2-DAY22-NguyenVanNhi-Model-Serving)
- **Agents & Security:** [ReAct Loop Agent](https://github.com/nguyenvannhi242/K5-L3A-DAY04-NguyenVanNhi-2A202603697-ReactLoopAgent) · [Retrieval & Context](https://github.com/nguyenvannhi242/K5-L3A-DAY07-2A202603697-NguyenVanNhi-RetrievalContext) · [Guardrails & HITL](https://github.com/nguyenvannhi242/K5-L3A-DAY11-NguyenVanNhi-2A202603697-Guardrails-HITL-Responsible-AI) · [Gateway, MCP & A2A](https://github.com/nguyenvannhi242/K5-Track2-Day23-2A202603697-NguyenVanNhi-Gateway-MCP-A2A) · [Agent Sandboxing](https://github.com/nguyenvannhi242/K5-L3L4-Track2-Day24-NguyenVanNhi-2A202603697-Agent-Sandboxing-Safe-Execution)
- **Eval, SRE & FinOps:** [Evaluation & Failure Analysis](https://github.com/nguyenvannhi242/K5-L3A-DAY09-NguyenVanNhi-2A202603697-EvaluationandFailureAnalysis) · [Benchmark & Observability](https://github.com/nguyenvannhi242/K5-L3A-DAY14-NguyenVanNhi-2A202603697-Deployment-Benchmark-Observability) · [AI SRE](https://github.com/nguyenvannhi242/K5-L3L4-Track2-Day25-NguyenVanNhi-2A202603697-Site-Reliability-Engineering-for-AI) · [LLMOps & AgentOps](https://github.com/nguyenvannhi242/K5-Track2-DAY26-NguyenVanNhi-2A202603697-LLMOps-AgentOps-Release-Observability) · [FinOps for Agents](https://github.com/nguyenvannhi242/K5-L3L4-Track2-Day27-NguyenVanNhi-2A202603697-FinOps-Unit-Economics-For-Agents)

</details>

---

### Core Technical Stack

| Layer | Technologies |
| :--- | :--- |
| **LLM, Agents & ML** | `Python` · `PyTorch` · `Hugging Face` · `LangGraph` · `LangChain` · `LiteLLM` · `MCP` · `A2A` · `Ollama` · `LightGBM` · `SHAP` |
| **Search, Vector & Data** | `Elasticsearch 8` · `Qdrant` · `ChromaDB` · `Apache Kafka (KRaft)` · `Debezium` · `Delta Lake` · `MinIO` · `Airflow` · `PostgreSQL` |
| **Backend, Policy & Infra** | `FastAPI` · `Django` · `Docker / Compose` · `Celery` · `Redis` · `Open Policy Agent (OPA)` · `Linux / Shell` |
| **Observability & SRE** | `Prometheus` · `Grafana` · `Langfuse` · `OpenTelemetry` · `GitHub Actions` |

---

### Engineering Telemetry

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/metrics-light.svg" />
    <img alt="GitHub Engineering Telemetry" src="./assets/metrics-dark.svg" width="100%" />
  </picture>
</div>

---

<p align="center">
  <sub>Open to <b>AI Engineer</b>, <b>LLM Systems</b>, and <b>MLOps / Production ML</b> collaborations · <a href="mailto:nguyenvannhi224@gmail.com">nguyenvannhi224@gmail.com</a></sub>
</p>
