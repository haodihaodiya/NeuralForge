"""Tests for NeuralForge CLI."""

from click.testing import CliRunner

from neuralforge.cli import main


def test_cli_version():
    runner = CliRunner()
    result = runner.invoke(main, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output


def test_cli_help():
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "NeuralForge" in result.output


def test_train_help():
    runner = CliRunner()
    result = runner.invoke(main, ["train", "--help"])
    assert result.exit_code == 0
    assert "config" in result.output.lower()


def test_deploy_help():
    runner = CliRunner()
    result = runner.invoke(main, ["deploy", "--help"])
    assert result.exit_code == 0
    assert "model" in result.output.lower()


def test_serve_help():
    runner = CliRunner()
    result = runner.invoke(main, ["serve", "--help"])
    assert result.exit_code == 0
    assert "port" in result.output.lower()
