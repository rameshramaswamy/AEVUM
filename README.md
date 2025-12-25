# AEVUM: Enterprise AI Copilot for Longevity

**AEVUM** is a sophisticated, multi-agent intelligence platform designed to extend human healthspan. It unifies high-velocity wearable data (Oura, Apple Health, Dexcom), longitudinal blood biomarkers, and the latest clinical research into a personalized, trackable reasoning engine.

Unlike generic LLM wrappers, **AEVUM** utilizes a **Deterministic-Probabilistic Hybrid Architecture**, ensuring that health advice is grounded in clinical truth, mathematically verified, and secured within a HIPAA-compliant infrastructure.

---

##  High-Level Architecture

The platform is modularized into five distinct, enterprise-grade layers:

1.  **AEVUM-SHIELD (Security & Infra):** A zero-trust foundation using GCP, GKE, and Keycloak. Handles IAM, KMS encryption, and network isolation.
2.  **AEVUM-NEXUS (Data Ingestion):** The "Circulatory System." Manages OAuth2 connectors, data normalization into a **Unified Health Schema (UHS)**, and time-series persistence via **TimescaleDB**.
3.  **AEVUM-CORPUS (Knowledge Layer):** The "Medical Brain." A RAG-driven library of clinical journals and longevity protocols using **PGVector** and **Semantic Caching**.
4.  **AEVUM-MIND (Reasoning Engine):** The "Frontal Lobe." A multi-agent orchestrator built on **LangGraph** that coordinates specialized agents (Physiologist, Bio-Chemist) for holistic health analysis.
5.  **AEVUM-SENTINEL (Hardening & Evals):** The "Immune System." Enforces deterministic clinical guardrails, monitors model drift via **LangSmith**, and exports de-identified analytics to **BigQuery**.

---

##  Tech Stack

-   **Backend:** Python 3.11, FastAPI, Pydantic V2
-   **AI & Logic:** LangChain, LangGraph, LlamaIndex, OpenAI (GPT-4o), Google Vertex AI (Gemini 1.5 Pro)
-   **Data Persistence:** PostgreSQL (Relational), TimescaleDB (Time-series), PGVector (Embeddings), Redis (Caching & State)
-   **Infrastructure:** Google Cloud Platform (GCP), GKE (Autopilot), Terraform, Docker
-   **CI/CD:** GitHub Actions, Blue/Green Deployment Strategy
-   **Security:** Keycloak (OIDC), GCP KMS, Secret Manager, Cloud Armor (WAF)

---

##  Key Features

-   **Unified Health Schema (UHS):** Standardizes disparate data from Oura, Dexcom, and Lab reports into a single queryable format.
-   **Stochastic Projections:** "What-if" tools that simulate how behavioral changes (e.g., +1h sleep) will impact future biomarkers (e.g., HRV or HbA1c).
-   **Clinical Consensus:** A multi-agent flow where a "Chief Medical Integrator" node synthesizes inputs from different specialists to find cross-domain correlations.
-   **Semantic Caching:** Uses Redis Vector Similarity Search to serve recurring health queries in <10ms, reducing LLM costs and latency.
-   **Deterministic Guardrails:** A non-LLM safety layer that hard-blocks interventions if they conflict with a user's known medications.
-   **Long-term Health Biography:** A recursive summarization loop that evolves a user's permanent profile based on every interaction.

---

##  Project Structure

```text
aevum/
├── aevum_shield/      # IAM, Vault, and Infrastructure (Phase 1)
├── aevum_nexus/       # Data Pipelines & TimescaleDB (Phase 2)
├── aevum_corpus/      # RAG, Vector Search, & Clinical Reference (Phase 3)
├── aevum_mind/        # Multi-Agent Reasoning & LangGraph (Phase 4)
└── aevum_sentinel/    # Guardrails, Observability, & Analytics (Phase 5)
```

---

##  Getting Started

### Prerequisites
- Python 3.11+
- Docker & Kubernetes (kubectl)
- Google Cloud SDK
- Redis Stack (for Vector Search)
- PostgreSQL with `pgvector` and `timescaledb` extensions

### Installation
1. Clone the repository and navigate to the desired module:
   ```bash
   git clone https://github.com/your-repo/aevum.git
   cd aevum/aevum_mind
   ```

2. Set up the environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Configure Environment Variables:
   Create a `.env` file based on the `.env.example` in each module.

### Deployment (GKE)
AEVUM uses Terraform for infrastructure provisioning and GitHub Actions for deployment.
```bash
cd aevum_shield/infra/terraform
terraform init
terraform apply
```

---

##  Security & Compliance

-   **HIPAA Compliance:** Integrated **PHIScrubber** ensures all PII/PHI is redacted before leaving the secure environment for analytics.
-   **Data At Rest:** Encrypted via GCP KMS with 90-day automatic key rotation.
-   **Network:** Private GKE clusters with restricted egress via Cloud NAT and Network Policies.
-   **Auditability:** Every reasoning step is traced in **LangSmith** and logged to an immutable **BigQuery** audit table.

---

##  Analytics & Research

The `AEVUM-SENTINEL` layer pipes de-identified health data into **Google BigQuery**, enabling population-level longitudinal studies on the efficacy of AI-driven longevity interventions.

---

##  License
Copyright © 2025 AEVUM Health. All rights reserved. Specialized for enterprise longevity research and clinical integration.