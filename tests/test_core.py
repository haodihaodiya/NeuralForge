"""Tests for NeuralForge core module."""

import pytest

from neuralforge.core import Config, TrainConfig, Trainer, TrainMetrics


class TestTrainConfig:
    def test_default_config(self):
        config = TrainConfig()
        assert config.epochs == 100
        assert config.batch_size == 32
        assert config.learning_rate == 1e-3
        assert config.optimizer == "adam"
        assert config.early_stopping is True
        assert config.seed == 42

    def test_custom_config(self):
        config = TrainConfig(epochs=50, batch_size=64, learning_rate=0.01)
        assert config.epochs == 50
        assert config.batch_size == 64
        assert config.learning_rate == 0.01

    def test_invalid_epochs(self):
        with pytest.raises(Exception):
            TrainConfig(epochs=0)

    def test_invalid_learning_rate(self):
        with pytest.raises(Exception):
            TrainConfig(learning_rate=-0.001)


class TestConfig:
    def test_from_dict(self):
        data = {"train": {"epochs": 50, "batch_size": 128}}
        config = Config.from_dict(data)
        assert config.train.epochs == 50
        assert config.train.batch_size == 128

    def test_from_yaml(self, tmp_path):
        yaml_content = """\ntrain:\n  epochs: 30\n  batch_size: 16\n  learning_rate: 0.005\n"""
        yaml_file = tmp_path / "test_config.yaml"
        yaml_file.write_text(yaml_content)
        config = Config.from_yaml(yaml_file)
        assert config.train.epochs == 30
        assert config.train.batch_size == 16
        assert config.train.learning_rate == 0.005


class TestTrainer:
    def test_init_with_config(self):
        config = Config()
        trainer = Trainer(config)
        assert trainer.config is config
        assert trainer.metrics.best_metric == 0.0

    def test_fit_without_model_raises(self):
        config = Config()
        trainer = Trainer(config)
        with pytest.raises(ValueError, match="No model provided"):
            trainer.fit()


class TestTrainMetrics:
    def test_default_metrics(self):
        metrics = TrainMetrics()
        assert metrics.best_metric == 0.0
        assert metrics.best_epoch == 0
        assert metrics.total_epochs == 0
        assert len(metrics.history["train_loss"]) == 0
