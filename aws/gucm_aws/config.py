"""Minimal AWS adapter configuration for GUCM-H."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AwsConfig:
    """Cloud run configuration placeholders."""

    region: str = "us-east-1"
    cluster: str = "gucm"
    task_family: str = "gucm-pipeline"

    def validate(self) -> None:
        """Raise ``ValueError`` if a required field is empty."""
        if not self.region:
            raise ValueError("region is required")
        if not self.cluster:
            raise ValueError("cluster is required")


def load_default_config() -> AwsConfig:
    """Return the default adapter configuration (no environment or credential is read)."""
    return AwsConfig()
