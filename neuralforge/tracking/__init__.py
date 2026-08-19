"""Experiment tracking — log, compare, and visualize training runs."""

from __future__ import annotations

from typing import Any


class ExperimentTracker:
    """Unified experiment tracking interface."""

    def __init__(self, backend: str = "mlflow", project: str = "neuralforge") -> None:
        self.backend = backend
        self.project = project

    def log_metrics(self, metrics: dict[str, float], step: int | None = None) -> None:
        """Log metrics for the current run."""
        raise NotImplementedError

    def log_params(self, params: dict[str, Any]) -> None:
        """Log hyperparameters for the current run."""
        raise NotImplementedError

    def log_artifact(self, path: str) -> None:
        """Log an artifact (file) for the current run."""
        raise NotImplementedError

    def start_run(self, name: str | None = None) -> None:
        """Start a new experiment run."""
        raise NotImplementedError

    def end_run(self) -> None:
        """End the current experiment run."""
        raise NotImplementedError
