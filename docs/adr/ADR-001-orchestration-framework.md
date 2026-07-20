# ADR-001: Select LangGraph as the Primary Agent Orchestrator

## Status

Accepted

---

## Context

The AI Fraud Detection Platform requires:

- Multi-step workflows
- Stateful execution
- Human approval
- Retry mechanisms
- Tool calling
- Conditional routing
- Auditability

Several orchestration frameworks were considered.

---

## Decision

The project will use **LangGraph** as the primary orchestration framework.

LangChain will be used for:

- LLM integrations
- Prompt templates
- Tool integrations
- Retrieval
- Memory

---

## Reasons

LangGraph provides:

- Stateful workflows
- Graph-based execution
- Human-in-the-loop support
- Retry capability
- Conditional routing
- Better debugging
- Better production support

---

## Consequences

### Advantages

- Better scalability
- Easier debugging
- More reliable workflows
- Clear execution paths
- Production readiness

### Trade-offs

- Slightly steeper learning curve
- More initial setup