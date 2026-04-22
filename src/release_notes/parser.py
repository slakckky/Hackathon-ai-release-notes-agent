"""
Parse raw release note records into structured objects used by the comparison step.

Referenced CLAUDE.md section: "Output specification" — each change must expose a
reference number, size, whether configuration is required, and a URL.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ReleaseNote:
    """A single release note change, ready for comparison."""

    reference_number: str
    module: str
    title: str
    description: str
    size: str
    configuration_required: bool
    url: str


def parse_release_notes(
    raw_notes: list[dict[str, Any]],
    run_id: str,
) -> list[ReleaseNote]:
    """Convert raw records into structured ``ReleaseNote`` objects."""
    raise NotImplementedError(
        "TODO: map raw scraper output to ReleaseNote objects. "
        "See CLAUDE.md — Output specification."
    )
