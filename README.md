# Trading Bot — Affiliates News → Parent Trading (Starter Repo)

This is a starter scaffold for the "news-on-affiliates → trade-the-parent" system.
It contains stub Databricks notebooks, Neo4j loader scripts, a simple backtester, and utilities.

**What’s included**
- Databricks notebooks (DLT) stubs
- Neo4j schema & loader stubs
- Dummy backtester + portfolio sizing
- MLflow-ready logging utility
- A simple evaluation notebook

**How to use**
1. Unzip and open the repo.
2. Create a Python virtualenv and `pip install -r requirements.txt`.
3. Populate `config/*.yaml` with your credentials (Databricks, Neo4j).
4. Fill in the NLP & ingestion pieces and run backtester.

