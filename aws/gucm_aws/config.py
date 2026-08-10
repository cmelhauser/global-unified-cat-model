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
        if not self.region:
            raise ValueError("region is required")
        if not self.cluster:
            raise ValueError("cluster is required")


def load_default_config() -> AwsConfig:
    return AwsConfig()
