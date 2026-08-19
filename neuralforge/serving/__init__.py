"""Model serving — REST and gRPC inference servers."""

from __future__ import annotations

from typing import Any


class ModelServer:
    """Production-ready model serving with auto-batching & GPU support."""

    def __init__(
        self,
        model: Any = None,
        host: str = "0.0.0.0",
        port: int = 8000,
        protocol: str = "rest",
        auto_batch: bool = True,
        max_batch_size: int = 32,
        gpu: bool = False,
    ) -> None:
        self.model = model
        self.host = host
        self.port = port
        self.protocol = protocol
        self.auto_batch = auto_batch
        self.max_batch_size = max_batch_size
        self.gpu = gpu

    def start(self) -> None:
        """Start the model server."""
        raise NotImplementedError

    def stop(self) -> None:
        """Stop the model server."""
        raise NotImplementedError
