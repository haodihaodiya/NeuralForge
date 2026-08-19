# Contributing to NeuralForge

Thank you for your interest in contributing to NeuralForge! 🎉

## 🌍 Language / 语言

This project uses English for code & documentation, with Chinese translations where helpful.
本项目代码和文档以英文为主，适当提供中文翻译。

## 🛠️ Setup / 环境搭建

```bash
git clone https://github.com/YOUR_USERNAME/NeuralForge.git
cd NeuralForge
pip install -e ".[dev]"
pre-commit install
```

## 📝 Code Style / 代码风格

- We use [Ruff](https://github.com/astral-sh/ruff) for linting & formatting
- Line length: 100 characters
- Type hints are required for all public APIs
- Docstrings follow Google style

```bash
ruff check .
ruff check --fix .
```

## 🧪 Testing / 测试

- All new features must include tests
- Run the test suite before submitting a PR:

```bash
pytest tests/ -v
```

## 📋 Pull Request Process / PR 流程

1. Create a feature branch from `main`
2. Make your changes with clear commit messages
3. Add tests for new functionality
4. Ensure all tests pass and linting is clean
5. Open a PR with a clear description

## 🏷️ Commit Messages / 提交信息

We follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `refactor:` Code refactoring
- `test:` Adding tests
- `chore:` Maintenance tasks

## 💡 Feature Requests / 功能建议

Open an issue with the label `enhancement`.

## 🐛 Bug Reports / Bug 报告

Open an issue with the label `bug`.

---

Thank you for making NeuralForge better! 🙏
