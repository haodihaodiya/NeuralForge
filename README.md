# NeuralForge

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/PyTorch-2.0+-orange.svg" alt="PyTorch">
  <img src="https://img.shields.io/pypi/v/neuralforge.svg" alt="PyPI">
</p>

<p align="center">
  <strong>🧠 NeuralForge</strong> — An intelligent ML model training & deployment toolkit.<br/>
  从数据到生产，一站式简化机器学习全流程。
</p>

---

## ✨ Features / 特性

- 🚀 **One-Click Training** — Declarative config-driven training with auto hyperparameter tuning
- 📊 **Smart Experiment Tracking** — Built-in experiment management with rich visualization
- 🔧 **Model Compression** — Pruning, quantization, and knowledge distillation out of the box
- 🐳 **One-Command Deploy** — Export to ONNX/TensorRT, Docker, or serverless with a single CLI
- 📡 **Model Serving** — Production-ready REST/gRPC serving with auto-batching & GPU support
- 🔗 **Pipeline Orchestration** — DAG-based ML pipeline builder with caching & resumption
- 🧪 **AutoML** — Neural Architecture Search (NAS) and automated feature engineering

## 🚀 Quick Start / 快速开始

### Installation / 安装

```bash
pip install neuralforge
```

### Train a Model / 训练模型

```python
from neuralforge import Trainer, Config

# Define your training config
config = Config.from_yaml("config.yaml")

# Launch training with one line
trainer = Trainer(config)
metrics = trainer.fit()
print(f"Best accuracy: {metrics.best_metric:.4f}")
```

### Deploy to Production / 部署到生产环境

```bash
neuralforge deploy --model ./checkpoints/best.pt --target docker --gpu
```

## 📖 Documentation / 文档

Full documentation is available at [neuralforge.readthedocs.io](https://neuralforge.readthedocs.io)

| Section | Description |
|---------|-------------|
| [Getting Started](docs/getting-started.md) | Installation & first project |
| [Training Guide](docs/training.md) | Config-driven training tutorial |
| [Deployment](docs/deployment.md) | Export & serve your models |
| [AutoML](docs/automl.md) | NAS & auto feature engineering |
| [API Reference](docs/api.md) | Full API documentation |

## 🏗️ Architecture / 架构

```
NeuralForge
├── neuralforge/
│   ├── core/          # Core training engine
│   ├── automl/        # AutoML & NAS modules
│   ├── compression/   # Model pruning & quantization
│   ├── serving/       # Model serving (REST/gRPC)
│   ├── pipeline/      # DAG pipeline orchestration
│   ├── tracking/      # Experiment tracking
│   └── cli/           # Command-line interface
├── configs/           # Example training configs
├── tests/             # Test suite
└── docs/              # Documentation
```

## 🛠️ Development / 开发

```bash
# Clone the repo
git clone https://github.com/haodihaodiya/NeuralForge.git
cd NeuralForge

# Install in dev mode
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Start contributing
pre-commit install
```

## 🤝 Contributing / 贡献

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License / 许可证

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Built with ❤️ by <a href="https://github.com/haodihaodiya">haodihaodiya</a><br/>
  ⭐ Star us on GitHub — it helps!
</p>
