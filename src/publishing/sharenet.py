"""
Publish the generated PowerPoint to ShareNet via the ShareNet API.

Referenced CLAUDE.md sections: "Purpose of the agent", "Approval flow",
"Data & access". Only call this after IT-consultant approval.
"""

from __future__ import annotations

from pathlib import Path


def publish_to_sharenet(deck_path: Path, run_id: str) -> str:
    """Upload the PowerPoint to ShareNet and return the published URL.

    Requires credentials: SHARENET_* (see .env.example).
    """
    raise NotImplementedError(
        "TODO: upload the deck through the ShareNet API. "
        "See CLAUDE.md — Approval flow (only publish after approval)."
    )
