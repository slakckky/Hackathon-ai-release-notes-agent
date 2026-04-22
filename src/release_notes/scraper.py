"""
Scrape the SAP SuccessFactors Release Notes site.

Referenced CLAUDE.md sections: "Purpose of the agent", "Scope / boundaries",
"Data & access". Requires an S-User ID credential.

Self-recovery: errors here are allowed to be retried by the agent
(see CLAUDE.md — Error handling).
"""

from __future__ import annotations

from typing import Any


def scrape_release_notes(run_id: str) -> list[dict[str, Any]]:
    """Return the raw release note records found on the SAP site.

    In the test phase, return all available historical data. In production,
    return only the newest release (see CLAUDE.md — Scope / boundaries).

    Requires credentials: SAP_RELEASE_NOTES_* (see .env.example).
    """
    raise NotImplementedError(
        "TODO: implement release notes scraping using the S-User ID credentials. "
        "See CLAUDE.md — Data & access."
    )
