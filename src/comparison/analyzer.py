"""
Compare release notes against the current configuration using Azure OpenAI.

Referenced CLAUDE.md sections: "Tools you use", "Data & access",
"What the agent must NEVER do" — personal data of Agrifirm employees must
not be sent to the LLM.
"""

from __future__ import annotations

from dataclasses import dataclass

from src.configuration.extractor import ConfigurationDocument
from src.release_notes.parser import ReleaseNote


@dataclass(frozen=True)
class ChangeImpact:
    """Outcome of comparing a single release note with the configuration."""

    release_note: ReleaseNote
    impacted_configuration: list[ConfigurationDocument]
    before_description: str
    after_description: str


def compare_release_notes_with_configuration(
    notes: list[ReleaseNote],
    configuration: list[ConfigurationDocument],
    run_id: str,
) -> list[ChangeImpact]:
    """Return a list of changes that impact Agrifirm's configuration.

    Only changes with actual impact should be returned. Strip any personal data
    from inputs before calling Azure OpenAI (see CLAUDE.md — NEVER rules).

    Requires credentials: AZURE_OPENAI_* (see .env.example).
    """
    raise NotImplementedError(
        "TODO: call Azure OpenAI to identify configuration impact per release note. "
        "See CLAUDE.md — Data & access and NEVER rules."
    )
