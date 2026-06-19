# Agent Evaluation Platform

A lightweight agent evaluation and observability framework built to evaluate the quality, performance, and behavior of AI agent workflows.

This repository evaluates the LangGraph-based Investment Research Agent and demonstrates concepts commonly used in modern AI evaluation platforms such as LangSmith, OpenAI Evals, Agent Platform Evaluation, and enterprise AI governance frameworks.

---

## Objective

Building an AI agent is only half the problem.

Production AI systems require answers to questions such as:

* Is the agent producing high-quality outputs?
* Which part of the workflow is weak?
* How consistent are responses?
* How long does execution take?
* How can we compare versions of an agent?

This repository provides a foundation for answering those questions.

---

## Relationship to Other Repositories

### Repository 1

Google ADK Investment Research Agent

Focus:

* Multi-Agent Workflows
* Tool Calling
* Explainability

### Repository 2

LangGraph Investment Research Agent

Focus:

* StateGraph Orchestration
* Conditional Routing
* Reflection Loops
* LangSmith Observability

### Repository 3 (This Repository)

Agent Evaluation Platform

Focus:

* LLM-as-a-Judge
* Trajectory Evaluation
* Latency Tracking
* Scorecards
* Evaluation Dashboards
* Agent Quality Measurement

---

## Evaluation Architecture

```text id="98v32o"
Evaluation Dataset
        ↓

Evaluator
        ↓

LangGraph Agent API
        ↓

Agent Response
        ↓

LLM Judge
        ↓

Trajectory Judge
        ↓

Evaluation Results
        ↓

Scorecard
        ↓

Dashboard
```

---

## Evaluation Dataset

The evaluation dataset contains representative business questions used to test the agent.

Example:

```json id="k9e1hy"
[
  {
    "question":
    "Analyze Microsoft as an investment opportunity"
  },
  {
    "question":
    "Analyze Nvidia as an investment opportunity"
  },
  {
    "question":
    "Analyze Apple as an investment opportunity"
  }
]
```

The dataset serves as a repeatable benchmark for future agent versions.

---

## Evaluation Types

### 1. Final Output Evaluation

The generated report is evaluated using an LLM Judge.

Evaluation Criteria:

* Accuracy
* Completeness
* Reasoning
* Investment Quality
* Overall Quality

Example:

```json id="y3e5dz"
{
  "accuracy": 8,
  "completeness": 8,
  "reasoning": 9,
  "investment_quality": 8,
  "overall": 8
}
```

---

### 2. Trajectory Evaluation

Instead of evaluating only the final output, the workflow itself is evaluated.

Workflow:

```text id="u1k7pq"
Planner
 ↓

Research
 ↓

Financial
 ↓

Writer
```

Each stage receives an independent score.

Example:

```json id="ah2y56"
{
  "planner_score": 8,
  "research_score": 9,
  "financial_score": 7,
  "writer_score": 8,
  "overall_score": 8
}
```

This helps identify weak components of the workflow.

---

### 3. Latency Evaluation

Execution time is measured for every evaluation run.

Example:

```json id="r4j6wm"
{
  "latency_seconds": 103.69
}
```

This provides a simple performance benchmark.

---

## Observability

Each evaluation run is stored in:

```text id="4b2xrn"
results/evaluation_results.json
```

Stored information includes:

* Question
* Latency
* Final Report Evaluation
* Trajectory Evaluation

This creates a historical record of agent performance.

---

## Agent Scorecards

The platform aggregates evaluation results across multiple runs.

Example:

```text id="o4q2pc"
Planner Average: 8.2

Research Average: 8.8

Financial Average: 7.3

Writer Average: 8.0

Overall Average: 8.1
```

This helps identify:

* Strongest Node
* Weakest Node
* Improvement Opportunities

---

## Dashboard

A lightweight FastAPI dashboard provides a consolidated view of evaluation metrics.

Metrics include:

* Total Evaluations
* Average Latency
* Average Planner Score
* Average Research Score
* Average Financial Score
* Average Writer Score
* Overall Agent Score

The dashboard demonstrates how evaluation results can be operationalized and monitored.

---

## Technology Stack

### Evaluation

* LLM-as-a-Judge
* Trajectory Evaluation
* Scorecards

### Backend

* FastAPI
* Requests

### AI

* Vertex AI
* Gemini 2.5 Flash

### Data

* JSON Evaluation Datasets
* JSON Evaluation Logs

### Development

* Python 3.12
* GitHub

---

## Local Development

Run the LangGraph Agent:

```bash id="w4j7ep"
cd investment_research_agent_langgraph

uvicorn app:app --reload
```

Run Evaluations:

```bash id="w8z6me"
python evaluator.py
```

Generate Scorecard:

```bash id="i3m8qn"
python scorecard.py
```

Run Dashboard:

```bash id="mk2l8r"
uvicorn dashboard:app --reload --port 8001
```

---

## Key Learnings

This repository demonstrates several concepts used in modern agent evaluation systems:

### Evaluation

* Benchmark Datasets
* LLM-as-a-Judge
* Trajectory Evaluation
* Quality Scoring

### Observability

* Evaluation Logging
* Latency Tracking
* Historical Performance Analysis

### Agent Assessment

* Workflow Quality Measurement
* Node-Level Scoring
* Agent Scorecards

The primary purpose of this repository is to learn how AI agents are evaluated, measured, and monitored after they have been built, complementing the orchestration and observability capabilities implemented in the LangGraph repository.
