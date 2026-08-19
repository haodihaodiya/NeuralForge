"""Core training engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

import yaml
from pydantic import BaseModel, Field


class TrainConfig(BaseModel):
    """Training configuration model."""

    epochs: int = Field(default=100, ge=1, description="Number of training epochs")
    batch_size: int = Field(default=32, ge=1, description="Batch size")
    learning_rate: float = Field(default=1e-3, gt=0, description="Learning rate")
    optimizer: str = Field(default="adam", description="Optimizer name")
    scheduler: Optional[str] = Field(default=None, description="LR scheduler name")
    weight_decay: float = Field(default=0.0, ge=0, description="Weight decay")
    gradient_clip: Optional[float] = Field(default=None, gt=0, description="Gradient clipping value")
    early_stopping: bool = Field(default=True, description="Enable early stopping")
    patience: int = Field(default=10, ge=1, description="Early stopping patience")
    checkpoint_dir: str = Field(default="./checkpoints", description="Checkpoint directory")
    device: str = Field(default="auto", description="Device: auto/cpu/cuda")
    seed: Optional[int] = Field(default=42, description="Random seed for reproducibility")


class Config:
    """Top-level configuration container."""

    def __init__(self, train: TrainConfig | None = None, **extras: Any) -> None:
        self.train = train or TrainConfig()
        self.extras = extras

    @classmethod
    def from_yaml(cls, path: str | Path) -> Config:
        """Load configuration from a YAML file."""
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        train_data = data.pop("train", {})
        return cls(train=TrainConfig(**train_data), **data)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Config:
        """Load configuration from a dictionary."""
        train_data = data.pop("train", {})
        return cls(train=TrainConfig(**train_data), **data)


@dataclass
class TrainMetrics:
    """Container for training metrics."""

    best_metric: float = 0.0
    best_epoch: int = 0
    final_train_loss: float = float("inf")
    final_val_loss: float = float("inf")
    total_epochs: int = 0
    history: dict[str, list[float]] = field(
        default_factory=lambda: {"train_loss": [], "val_loss": [], "metric": []}
    )


class Trainer:
    """Main training orchestrator."""

    def __init__(self, config: Config) -> None:
        self.config = config
        self.metrics = TrainMetrics()
        self._model: Any = None
        self._optimizer: Any = None

    def fit(
        self,
        model: Any = None,
        train_loader: Any = None,
        val_loader: Any = None,
    ) -> TrainMetrics:
        """Run the training loop.

        Args:
            model: A PyTorch model (nn.Module). If None, must be set via set_model().
            train_loader: Training data loader.
            val_loader: Validation data loader.

        Returns:
            TrainMetrics with training results.
        """
        if model is not None:
            self._model = model

        if self._model is None:
            raise ValueError("No model provided. Pass a model to fit() or call set_model() first.")

        # TODO: Implement full training loop
        return self.metrics

    def set_model(self, model: Any) -> None:
        """Set the model to train."""
        self._model = model

    def load_checkpoint(self, path: str | Path) -> None:
        """Resume training from a checkpoint."""
        raise NotImplementedError

    def export(self, output_dir: str | Path, format: str = "onnx") -> Path:
        """Export the trained model."""
        raise NotImplementedError
