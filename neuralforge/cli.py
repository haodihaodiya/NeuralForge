"""NeuralForge CLI — command-line interface."""

from __future__ import annotations

import click


@click.group()
@click.version_option(version="0.1.0", prog_name="neuralforge")
def main() -> None:
    """🧠 NeuralForge — An intelligent ML model training & deployment toolkit."""


@main.command()
@click.option("--config", "-c", default="config.yaml", help="Path to training config")
@click.option("--gpu", is_flag=True, help="Use GPU for training")
@click.option("--resume", default=None, help="Path to checkpoint to resume from")
def train(config: str, gpu: bool, resume: str | None) -> None:
    """🚀 Launch a training run."""
    click.echo(f"🚀 Starting training with config: {config}")
    if gpu:
        click.echo("   GPU mode enabled")
    if resume:
        click.echo(f"   Resuming from: {resume}")
    click.echo("   Training engine coming soon — stay tuned!")


@main.command()
@click.option("--model", "-m", required=True, help="Path to model checkpoint")
@click.option("--target", "-t", default="docker", type=click.Choice(["docker", "onnx", "tensorrt", "serverless"]), help="Deployment target")
@click.option("--gpu", is_flag=True, help="Enable GPU in deployment")
def deploy(model: str, target: str, gpu: bool) -> None:
    """📦 Deploy a trained model."""
    click.echo(f"📦 Deploying model: {model}")
    click.echo(f"   Target: {target}")
    if gpu:
        click.echo("   GPU enabled")
    click.echo("   Deployment engine coming soon — stay tuned!")


@main.command()
@click.option("--port", "-p", default=8000, help="Server port")
@click.option("--protocol", default="rest", type=click.Choice(["rest", "grpc"]), help="Serving protocol")
@click.option("--model", "-m", required=True, help="Path to model checkpoint")
def serve(model: str, port: int, protocol: str) -> None:
    """📡 Start a model serving endpoint."""
    click.echo(f"📡 Starting {protocol.upper()} server on port {port}")
    click.echo(f"   Model: {model}")
    click.echo("   Serving engine coming soon — stay tuned!")


if __name__ == "__main__":
    main()
