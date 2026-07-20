# AI Fraud Detection Platform

A production-oriented agentic AI platform for detecting, investigating, explaining, and escalating suspicious financial transactions.

## Project Status

Day 1: Project foundation and repository setup.

## Problem Statement

Financial institutions process large volumes of transactions and must identify suspicious activity quickly without overwhelming human investigators with false-positive alerts.

Traditional fraud models can generate risk scores, but investigators still need to collect evidence, inspect transaction history, review policies, explain decisions, and determine whether a case should be escalated.

This project combines machine learning, rule-based detection, retrieval-augmented generation, and controlled AI-agent workflows to support fraud investigations.

## Project Goals

- Detect suspicious financial transactions.
- Coordinate specialized fraud-investigation agents.
- Retrieve relevant customer, transaction, and policy evidence.
- Generate structured and explainable recommendations.
- Require human approval for high-impact actions.
- Provide complete auditability and observability.
- Demonstrate scalable and fault-tolerant architecture.

## Planned AI Agents

- Transaction Screening Agent
- Customer Risk Agent
- Investigation Agent
- Fraud Pattern Agent
- Compliance Agent
- Decision Agent
- Audit Agent
- Human Review Workflow

## Planned Technology Stack

- Python
- FastAPI
- LangGraph
- LangChain
- PostgreSQL
- Redis
- Kafka or Redpanda
- Vector database
- MLflow
- Docker
- Kubernetes
- Terraform
- OpenTelemetry
- Prometheus
- Grafana
- GitHub Actions
- AWS

## Safety Principles

- Human approval for high-impact decisions
- Least-privilege tool access
- Structured and validated AI outputs
- Complete decision audit trails
- PII protection
- Prompt-injection defenses
- Model and prompt version tracking
- Clear human accountability

## Repository Structure

- `agents/`: Agent implementations and tools
- `backend/`: APIs, configuration, schemas, and database code
- `docs/`: Architecture and project documentation
- `infrastructure/`: Docker, Kubernetes, Terraform, and Helm
- `monitoring/`: Metrics, dashboards, logs, and tracing
- `rag/`: Data ingestion, retrieval, and evaluation
- `tests/`: Unit, integration, load, and security tests
- `workflows/`: LangGraph and business workflows

## Development Roadmap

The platform will be developed incrementally over 30 days. Each day will produce documented, tested, and committed work.

See `docs/ROADMAP.md` and `docs/PROGRESS_TRACKER.md`.

## Disclaimer

This is a portfolio and learning project. It uses synthetic or publicly available data and must not be used to make real financial decisions without appropriate validation, governance, legal review, and human oversight.
