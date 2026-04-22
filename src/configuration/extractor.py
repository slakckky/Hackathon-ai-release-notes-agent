"""
Extract the current configuration documentation via the SAP SuccessFactors OData API.

Referenced CLAUDE.md sections: "Tools you use", "Data & access",
"Error handling — limits of self-recovery".

Self-recovery: errors here are NOT allowed to be auto-resolved — the agent must
escalate to the IT consultant.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ConfigurationDocument:
    """A single configuration document used in the comparison step."""

    module: str
    name: str
    text: str
    url: str


def extract_current_configuration(run_id: str) -> list[ConfigurationDocument]:
    """Return configuration documents fetched via SAP SuccessFactors OData.

    Only documents that contain configuration should be included — the LLM must
    not see other documents (see CLAUDE.md — Data & access).

    Requires credentials: SAP_SUCCESSFACTORS_* (see .env.example).
    """
    raise NotImplementedError(
        "TODO: call the SAP SuccessFactors OData API and return ConfigurationDocuments. "
        "Errors must be escalated, not auto-resolved (see CLAUDE.md — Error handling)."
    )
