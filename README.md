# AppWise AI — AI-Powered App Analysis & Recommendation Platform

AppWise AI is a modular, production-ready full-stack analytical platform that helps users decide which software applications best fit their active workflows. The framework connects local retrieval-augmented generation (RAG) capabilities with agentic routing to analyze features, reviews, real-time trends, and pricing.

---

## Technical Architecture

- **Frontend Interface:** Streamlit Engine (Dynamic dark theme rendering with interactive layout views, plot graphs, and direct comparison structures).
- **Orchestration Agent:** Deterministic routing tools combined with Gemini 2.5 Flash models to build structured solutions.
- **RAG Subsystem:** LangChain routing models paired with local Sentence-Transformer Vectorizing pipelines (`all-MiniLM-L6-v2`) and local `FAISS` memory indexing stores.

---

## Local Installation Guide

Follow these steps to configure and run the project locally on your system.

### 1. Clone & Set Up Directory Structure
Ensure you have Python 3.9+ installed, then verify that your directory layout matches the pattern below:
```text
appwise-ai/
├── app.py
├── config.py
├── requirements.txt
├── .env
├── data/
│   └── app_data.json
├── backend/
│   ├── agent.py
│   ├── rag_engine.py
│   └── tools.py
└── frontend/
    ├── components.py
    └── styles.py