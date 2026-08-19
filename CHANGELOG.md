# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-08-19

### Added
- Initial project structure and core modules
- `neuralforge.core` — Config-driven training engine with Pydantic validation
- `neuralforge.automl` — NAS controller & auto feature engineering (scaffold)
- `neuralforge.compression` — Pruning, quantization, knowledge distillation (scaffold)
- `neuralforge.serving` — REST/gRPC model server (scaffold)
- `neuralforge.pipeline` — DAG-based ML pipeline orchestration (scaffold)
- `neuralforge.tracking` — Experiment tracking with MLflow/W&B (scaffold)
- `neuralforge.cli` — CLI with `train`, `deploy`, `serve` commands
- Example training config (`configs/default.yaml`)
- Test suite for core and CLI modules
- MIT License
