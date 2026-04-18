# OpsLens

OpsLens is a local-first AIOps copilot that analyzes synthetic CloudWatch-style incidents and produces structured incident triage reports using feature extraction, rule-based hypothesis generation, and LLM synthesis.

## Overview

OpsLens is designed as a portfolio project focused on observability, anomaly reasoning, metric correlation, and incident triage support.

The project intentionally does not focus on preview environments, branch lifecycle management, cleanup automation, or smoke-test pipelines. Its core goal is different: take synthetic monitoring incidents, reason over their signals, estimate severity, suggest likely root causes, and generate safe next-step recommendations in a structured report format.

OpsLens runs locally with a local AWS-compatible emulator, stores generated reports in local or S3-compatible storage, and exposes the workflow through scripts and a FastAPI service layer.

## Problem Statement

Raw monitoring signals such as CPU usage, memory pressure, latency, request count, and error rate do not directly explain what is happening in a system. Engineers still need to:

1. interpret correlated signals
2. estimate urgency
3. distinguish meaningful incidents from noise
4. identify likely root-cause candidates
5. decide what to investigate next

OpsLens addresses this problem by transforming synthetic incident inputs into structured incident triage reports.

The goal is safe, explainable incident understanding.

The goal is not automated remediation.

## Scope

OpsLens is built to analyze synthetic incidents, extract meaningful signals, generate root-cause hypotheses, synthesize an incident report with an LLM, and store the result for later review.

It is not designed for auto-remediation, preview-environment workflows, or fully autonomous operations.

## Architecture

High-level flow:

```text
Synthetic incident/alarm
-> metric loader
-> feature extractor
-> rule engine
-> LLM synthesis layer
-> structured incident report
-> local/S3-compatible storage
-> API/report viewer
```

Current implementation maps closely to that architecture:

1. `data/incidents/*.json` provides synthetic incident inputs
2. `app/analyzer/feature_extractor.py` derives metric-level signals
3. `app/analyzer/rule_engine.py` generates rule-based hypotheses
4. `app/llm/synthesizer.py` builds the final incident report
5. `app/storage/` handles local and S3-compatible report persistence
6. `app/api/routes.py` exposes health, analyze, report, and markdown endpoints

## Features

Current project capabilities include:

1. synthetic incident dataset under `data/incidents/`
2. feature extraction over metric windows
3. rule-based hypothesis generation before LLM synthesis
4. structured `IncidentReport` output validated with Pydantic
5. local report persistence under `reports/`
6. S3-compatible storage helpers
7. FastAPI service endpoints for analysis and report retrieval
8. Docker Compose setup with a local AWS emulator
9. Terraform configuration for local infrastructure provisioning
10. evaluation script for severity accuracy and root-cause hit rate

## Recommended Stack

OpsLens is built around the following stack:

1. Python
2. FastAPI
3. Pydantic
4. Docker Compose
5. Floci as a local AWS emulator
6. Terraform
7. Ollama
8. Qwen2.5 7B Instruct or a similar local instruct model
9. optional Kubernetes manifests for later deployment practice

## Project Structure

```text
opslens/
├─ app/
│  ├─ api/
│  ├─ analyzer/
│  ├─ llm/
│  ├─ storage/
│  ├─ simulator/
│  └─ schemas/
├─ data/
│  └─ incidents/
├─ infra/
│  ├─ docker/
│  └─ terraform/
├─ k8s/
├─ reports/
├─ scripts/
├─ docker-compose.yml
├─ README.md
└─ requirements.txt
```

Key directories:

1. `app/api/` contains the FastAPI service
2. `app/analyzer/` contains feature extraction, rules, and orchestration
3. `app/llm/` contains prompt building, Ollama integration, and synthesis
4. `app/storage/` contains local and S3-compatible storage helpers
5. `app/schemas/` defines the typed input and output models
6. `data/incidents/` stores synthetic incident fixtures
7. `reports/` stores generated incident reports
8. `infra/terraform/` defines local AWS-style resources
9. `k8s/` contains optional Kubernetes manifests
10. `scripts/` contains CLI-style helpers for analysis, evaluation, upload, and event processing

## How It Works

The incident analysis pipeline works in four stages:

1. Incident load
   `scripts/analyze_incident.py` or the API loads an incident JSON file from `data/incidents/`.
2. Feature extraction
   Raw metric windows are converted into structured signals such as deltas, trends, and anomaly hints.
3. Rule-based hypothesis generation
   Deterministic logic produces likely cause candidates, severity hints, and review signals.
4. LLM synthesis
   The LLM converts the pre-analysis output into a structured `IncidentReport` with summary, probable causes, confidence, and recommended next steps.

In code, the orchestration lives in [app/analyzer/pipeline.py](/Users/buket/Documents/OpsLens/app/analyzer/pipeline.py:1).

## Example Incident Input

Example synthetic incident:

```json
{
  "incident_id": "inc-001",
  "service": "checkout-api",
  "environment": "dev",
  "metrics_window": {
    "cpu_utilization": { "values": [35, 42, 58, 76, 88] },
    "memory_utilization": { "values": [48, 50, 52, 55, 57] },
    "p95_latency_ms": { "values": [120, 140, 180, 260, 340] },
    "request_count": { "values": [900, 1100, 1450, 1900, 2400] },
    "error_rate_pct": { "values": [0.8, 1.0, 1.3, 1.8, 2.1] },
    "db_latency_ms": { "values": [18, 19, 21, 24, 27] }
  },
  "alarm_context": {
    "alarm_name": "HighLatencyAndCPU",
    "triggered": true,
    "trigger_reason": "CPU and p95 latency increased together above expected range"
  },
  "ground_truth": {
    "scenario": "traffic_spike",
    "expected_severity": "high",
    "expected_root_cause": "traffic_spike"
  }
}
```

## Sample Incident Report

Example generated report:

```json
{
  "incident_id": "inc-001",
  "summary": "High CPU usage and increased p95 latency with a traffic spike.",
  "severity": "high",
  "probable_causes": [
    "traffic_spike",
    "backend_load"
  ],
  "confidence": 0.8,
  "recommended_next_steps": [
    "Check for any new API endpoints or features deployed recently.",
    "Monitor database query performance and optimize slow queries."
  ],
  "review_required": false
}
```

The response schema is defined in [app/schemas/report.py](/Users/buket/Documents/OpsLens/app/schemas/report.py:1).

## Local Run

### 1. Start local infrastructure

```bash
docker compose up -d
```

This starts:

1. `floci` on port `4566`
2. `opslens-api` on port `8000`

### 2. Run the API locally without Docker

```bash
PYTHONPATH=. uvicorn app.api.main:app --host 0.0.0.0 --port 8000
```

Or use:

```bash
bash scripts/run_api.sh
```

### 3. Analyze an incident from the CLI

```bash
PYTHONPATH=. python scripts/analyze_incident.py data/incidents/inc-001.json
```

### 4. Call the API

Health:

```bash
curl http://localhost:8000/health
```

Analyze:

```bash
curl -X POST http://localhost:8000/incidents/analyze \
  -H "Content-Type: application/json" \
  -d '{"incident_id":"inc-001"}'
```

Fetch report:

```bash
curl http://localhost:8000/incidents/inc-001/report
```

Fetch markdown summary:

```bash
curl http://localhost:8000/incidents/inc-001/markdown
```

## API Endpoints

Current API endpoints:

1. `GET /health`
2. `POST /incidents/analyze`
3. `GET /incidents/{incident_id}/report`
4. `GET /incidents/{incident_id}/markdown`

The service implementation lives in [app/api/routes.py](/Users/buket/Documents/OpsLens/app/api/routes.py:1).

## Infrastructure

OpsLens is designed to be local-first.

Infrastructure pieces currently present in the repository:

1. `docker-compose.yml` for local orchestration
2. Floci-based local AWS emulator
3. Terraform configuration under `infra/terraform/`
4. S3-style report storage support
5. optional Kubernetes manifests under `k8s/`

Primary infrastructure target:

1. `opslens-reports` bucket
2. optional `opslens-incidents` bucket

## Roadmap

### Done

1. local environment setup with Docker Compose and Floci
2. Terraform files for local AWS-style provisioning
3. synthetic incident dataset under `data/incidents/`
4. feature extraction and rule-based hypothesis generation
5. Ollama-based LLM synthesis layer
6. end-to-end incident analysis pipeline
7. local and S3-compatible report storage helpers
8. FastAPI service endpoints for analysis and report retrieval
9. evaluation script for severity accuracy and root-cause hit rate
10. optional Kubernetes manifests

### In Progress

1. README and portfolio polish
2. stronger evaluation coverage
3. smoother local run and demo experience

### Planned

1. broader synthetic scenario coverage
2. event-driven incident triggering flow
3. richer markdown incident briefings
4. runbook-style recommendation formatting
5. multi-model support
6. deploy-context enrichment
7. historical incident memory
8. log-summary integration
9. more complete Kubernetes deployment story

## Evaluation

Evaluation support exists via [scripts/evaluate_reports.py](/Users/buket/Documents/OpsLens/scripts/evaluate_reports.py:1).

Current evaluation dimensions:

1. severity accuracy
2. root-cause hit rate
3. missing report detection

Planned future evaluation dimensions:

1. confidence calibration
2. false-positive handling quality
3. unsafe recommendation count
4. review-required quality

## Limitations

Current limitations include:

1. incidents are synthetic, not real CloudWatch exports
2. report quality depends on local model behavior and prompt quality
3. rule coverage is scenario-limited
4. recommendations are advisory only and intentionally conservative
5. the system is built for analysis and support, not action execution
6. evaluation is still relatively lightweight

## Future Improvements

Planned improvements:

1. broader synthetic scenario coverage
2. event-driven worker flow
3. markdown incident briefing improvements
4. runbook suggestion formatting
5. multi-model support
6. deploy-context enrichment
7. historical incident memory
8. log summary integration
9. stronger evaluation metrics
10. fuller Kubernetes deployment path

## Demo Flow

A simple demo flow looks like this:

1. start Floci and the API with Docker Compose
2. analyze a sample incident such as `inc-001`
3. inspect the generated JSON report in `reports/`
4. fetch the same report through the FastAPI endpoint
5. show the markdown incident summary endpoint
6. run the evaluation script across the generated reports

## One-Sentence Summary

OpsLens is a local-first, LLM-supported incident triage copilot that analyzes synthetic AWS monitoring incidents and produces severity estimates, root-cause candidates, and safe operational recommendations.
