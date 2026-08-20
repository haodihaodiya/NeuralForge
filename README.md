<div align="center">

# 🧠 NeuralForge

**An intelligent ML model training & deployment toolkit**

从数据到生产，一站式简化机器学习全流程

[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch 2.0+](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![CI](https://github.com/haodihaodiya/NeuralForge/actions/workflows/ci.yml/badge.svg)](https://github.com/haodihaodiya/NeuralForge/actions/workflows/ci.yml)

[English](#-features) · [中文](#-特性)

</div>

---

## ✨ Features

- 🚀 **One-Click Training** — Declarative config-driven training with auto hyperparameter tuning
- 📊 **Smart Experiment Tracking** — Built-in experiment management with MLflow & W&B integration
- 🔧 **Model Compression** — Pruning, quantization, and knowledge distillation out of the box
- 🐳 **One-Command Deploy** — Export to ONNX / TensorRT / Docker / Serverless with a single CLI
- 📡 **Model Serving** — Production-ready REST & gRPC serving with auto-batching & GPU support
- 🔗 **Pipeline Orchestration** — DAG-based ML pipeline builder with caching & resumption
- 🧪 **AutoML** — Neural Architecture Search (NAS) and automated feature engineering

## ✨ 特性

- 🚀 **一键训练** — 声明式配置驱动训练，自动超参调优
- 📊 **智能实验追踪** — 内置实验管理，支持 MLflow 和 W&B
- 🔧 **模型压缩** — 剪枝、量化、知识蒸馏开箱即用
- 🐳 **一键部署** — 单条命令导出 ONNX / TensorRT / Docker / Serverless
- 📡 **模型服务** — 生产级 REST & gRPC 推理服务，支持自动批处理与 GPU
- 🔗 **流水线编排** — 基于 DAG 的 ML 流水线，支持缓存与断点续跑
- 🧪 **AutoML** — 神经架构搜索（NAS）与自动特征工程

---

## 📦 Installation / 安装

```bash
# Basic install / 基础安装
pip install neuralforge

# With serving support / 含服务模块
pip install "neuralforge[serving]"

# With experiment tracking / 含实验追踪
pip install "neuralforge[tracking]"

# Everything / 全部安装
pip install "neuralforge[all]"
```

<details>
<summary>🔧 Install from source / 从源码安装</summary>

```bash
git clone https://github.com/haodihaodiya/NeuralForge.git
cd NeuralForge
pip install -e ".[dev]"
```

</details>

---

## 🚀 Quick Start / 快速开始

### 1. Train a Model / 训练模型

**Python API:**

```python
from neuralforge import Trainer, Config

# Load config from YAML / 从 YAML 加载配置
config = Config.from_yaml("configs/default.yaml")

# Or build from dict / 或从字典构建
config = Config.from_dict({
    "train": {
        "epochs": 50,
        "batch_size": 64,
        "learning_rate": 0.001,
        "optimizer": "adam",
        "early_stopping": True,
    }
})

# Launch training / 启动训练
trainer = Trainer(config)
metrics = trainer.fit(model=my_model, train_loader=train_dl, val_loader=val_dl)
print(f"Best accuracy: {metrics.best_metric:.4f} @ epoch {metrics.best_epoch}")
```

**CLI:**

```bash
neuralforge train --config configs/default.yaml --gpu
neuralforge train --config configs/default.yaml --resume checkpoints/last.pt
```

### 2. Deploy / 部署

```bash
# Export to Docker / 导出为 Docker
neuralforge deploy --model ./checkpoints/best.pt --target docker --gpu

# Export to ONNX / 导出为 ONNX
neuralforge deploy --model ./checkpoints/best.pt --target onnx

# Export to TensorRT / 导出为 TensorRT
neuralforge deploy --model ./checkpoints/best.pt --target tensorrt --gpu

# Serverless / 无服务器
neuralforge deploy --model ./checkpoints/best.pt --target serverless
```

### 3. Serve / 推理服务

```bash
# REST API / REST 接口
neuralforge serve --model ./checkpoints/best.pt --port 8000 --protocol rest

# gRPC / gRPC 接口
neuralforge serve --model ./checkpoints/best.pt --port 50051 --protocol grpc
```

---

## ⚙️ Configuration / 配置

NeuralForge uses YAML config files for training. Here's the default config (`configs/default.yaml`):

NeuralForge 使用 YAML 配置文件管理训练参数，默认配置如下：

```yaml
train:
  epochs: 100
  batch_size: 32
  learning_rate: 0.001
  optimizer: adam
  scheduler: cosine
  weight_decay: 0.0001
  gradient_clip: 1.0
  early_stopping: true
  patience: 10
  checkpoint_dir: ./checkpoints
  device: auto        # auto / cpu / cuda
  seed: 42
```

<details>
<summary>📋 Full config reference / 完整配置参考</summary>

| Parameter | Type | Default | Description / 说明 |
|-----------|------|---------|---------------------|
| `epochs` | int | 100 | Number of training epochs / 训练轮数 |
| `batch_size` | int | 32 | Batch size / 批大小 |
| `learning_rate` | float | 0.001 | Learning rate / 学习率 |
| `optimizer` | str | `"adam"` | Optimizer name / 优化器 |
| `scheduler` | str? | `None` | LR scheduler / 学习率调度器 |
| `weight_decay` | float | 0.0 | Weight decay / 权重衰减 |
| `gradient_clip` | float? | `None` | Gradient clipping value / 梯度裁剪 |
| `early_stopping` | bool | `True` | Enable early stopping / 早停 |
| `patience` | int | 10 | Early stopping patience / 早停耐心值 |
| `checkpoint_dir` | str | `"./checkpoints"` | Checkpoint directory / 检查点目录 |
| `device` | str | `"auto"` | Device: auto/cpu/cuda / 设备 |
| `seed` | int? | 42 | Random seed / 随机种子 |

</details>

---

## 🏗️ Architecture / 架构

```
NeuralForge
├── neuralforge/
│   ├── core/            # Core training engine / 核心训练引擎
│   │   ├── TrainConfig  #   Pydantic-validated config / Pydantic 验证配置
│   │   ├── Config       #   Top-level config container / 顶层配置容器
│   │   ├── Trainer      #   Training orchestrator / 训练编排器
│   │   └── TrainMetrics #   Metrics container / 指标容器
│   ├── automl/          # AutoML & NAS / 自动机器学习与架构搜索
│   │   ├── NASController       # Neural Architecture Search / 架构搜索
│   │   └── AutoFeatureEngineer # Auto feature engineering / 自动特征工程
│   ├── compression/     # Model compression / 模型压缩
│   │   ├── ModelPruner        # Pruning (magnitude, etc.) / 剪枝
│   │   ├── ModelQuantizer     # Quantization (PTQ/QAT) / 量化
│   │   └── KnowledgeDistiller # Knowledge distillation / 知识蒸馏
│   ├── serving/         # Model serving / 模型服务
│   │   └── ModelServer  # REST/gRPC server / REST/gRPC 服务器
│   ├── pipeline/        # Pipeline orchestration / 流水线编排
│   │   ├── PipelineStep # Single pipeline step / 单步
│   │   └── Pipeline     # DAG builder & executor / DAG 构建与执行
│   ├── tracking/        # Experiment tracking / 实验追踪
│   │   └── ExperimentTracker # MLflow/W&B backend / MLflow/W&B 后端
│   └── cli.py           # CLI: train / deploy / serve / 命令行接口
├── configs/             # Example configs / 示例配置
├── tests/               # Test suite / 测试套件
├── .github/             # CI, issue templates / CI 与 Issue 模板
├── pyproject.toml       # Package config / 包配置
├── CONTRIBUTING.md      # Contributing guide / 贡献指南
└── CHANGELOG.md         # Version history / 版本历史
```

---

## 🗺️ Roadmap / 路线图

| Module / 模块 | Status / 状态 | Description / 说明 |
|---|---|---|
| `core` — Config & Trainer | ✅ Scaffold | Pydantic config validation, Trainer API |
| `cli` — train / deploy / serve | ✅ Scaffold | Click-based CLI with 3 commands |
| `automl` — NAS & Feature Eng. | 🔧 Scaffold | API defined, implementation pending |
| `compression` — Prune / Quantize / Distill | 🔧 Scaffold | API defined, implementation pending |
| `serving` — REST & gRPC | 🔧 Scaffold | API defined, implementation pending |
| `pipeline` — DAG orchestration | 🔧 Scaffold | API defined, implementation pending |
| `tracking` — MLflow & W&B | 🔧 Scaffold | API defined, implementation pending |

> ✅ = API defined & tested · 🔧 = Scaffold, implementation in progress · ❌ = Not started

---

## 🛠️ Development / 开发

```bash
# Clone / 克隆
git clone https://github.com/haodihaodiya/NeuralForge.git
cd NeuralForge

# Dev install / 开发安装
pip install -e ".[dev]"

# Lint / 代码检查
ruff check .

# Type check / 类型检查
mypy neuralforge --ignore-missing-imports

# Run tests / 运行测试
pytest tests/ -v

# Pre-commit hooks / 提交钩子
pre-commit install
```

---

## 🤝 Contributing / 贡献

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

欢迎贡献！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

1. Fork the repository / Fork 仓库
2. Create your feature branch / 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. Commit your changes / 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch / 推送分支 (`git push origin feature/amazing-feature`)
5. Open a Pull Request / 提交 Pull Request

We follow [Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`

---

## 📄 License / 许可证

This project is licensed under the [MIT License](LICENSE).

本项目基于 [MIT 许可证](LICENSE) 开源。

---

<div align="center">

**Built with ❤️ by [haodihaodiya](https://github.com/haodihaodiya)**

⭐ If NeuralForge helps you, give it a star — it helps a lot!

如果 NeuralForge 对你有帮助，点个 ⭐ 吧！

</div>
