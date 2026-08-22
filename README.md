# Mission Telemetry Analytics Pipeline

[![CI](https://github.com/skytruong90/Mission-Telemetry-Analytics-Pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/skytruong90/Mission-Telemetry-Analytics-Pipeline/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)

A bounded-memory telemetry ETL and analytics pipeline for synthetic aerospace flight data. It validates JSONL records, derives engineering features, rolls up per-flight metrics, detects gaps/out-of-order samples, and writes analysis-ready CSV/JSON products.

![Architecture](docs/architecture.svg)

> Public educational project. All telemetry is synthetic and generic.

## Capabilities

- streaming JSONL ingestion without loading the full file into memory
- schema and monotonic-time validation
- derived speed magnitude, climb rate, specific energy surrogate, and health flags
- rolling min/max/mean statistics
- sequence-gap and time-gap detection
- analysis CSV plus mission summary JSON
- deterministic synthetic telemetry generator
- tests and CI smoke pipeline

## Run it

```bash
git clone https://github.com/skytruong90/Mission-Telemetry-Analytics-Pipeline.git
cd Mission-Telemetry-Analytics-Pipeline
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
telemetry-analytics generate output/demo.jsonl --samples 1000
telemetry-analytics process output/demo.jsonl --csv output/features.csv --summary output/summary.json
pytest
```

## What I learned / demonstrated

- telemetry pipelines benefit from validating sequence/time ordering at ingestion rather than during downstream analysis
- streaming transforms keep memory usage predictable for long simulations
- derived features should preserve their source time/sequence for traceability
- data-quality findings and analytics metrics belong in the same reproducible run summary
- synthetic generators make integration tests deterministic and portable

## Limitations

The schema and engineering features are intentionally generic. This repository demonstrates data-engineering patterns rather than a real mission telemetry format.
