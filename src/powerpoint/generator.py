"""
Generate the PowerPoint presentation with python-pptx.

Referenced CLAUDE.md section: "Output specification" — split slides per module;
each change shows reference number, size, configuration-required flag, and URL.
"""

from __future__ import annotations

from pathlib import Path

from src.comparison.analyzer import ChangeImpact


def generate_powerpoint(impact: list[ChangeImpact], run_id: str) -> Path:
    """Produce a .pptx file summarizing all impactful changes.

    Sections are split per SuccessFactors module. Each change slide contains:
    reference number, size of the change, whether configuration is required,
    and a URL to the specific release note. Slides also include before/after
    descriptions.

    Returns the path to the generated file (inside the project folder during
    the test phase, see CLAUDE.md — Output specification).
    """
    raise NotImplementedError(
        "TODO: build the deck with python-pptx. See CLAUDE.md — Output specification."
    )
