"""
Send notification emails to key-users via Microsoft Graph.

Referenced CLAUDE.md sections: "Purpose of the agent", "Key-users list",
"What the agent must NEVER do" — never send emails without IT consultant
approval on the PowerPoint output.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class KeyUser:
    """A single recipient from data/key_users.json."""

    email: str
    name: str
    module: str


def load_key_users(path: Path = Path("data/key_users.json")) -> list[KeyUser]:
    """Read the key-users list from the local JSON file."""
    with path.open("r", encoding="utf-8") as handle:
        raw = json.load(handle)
    return [KeyUser(**item) for item in raw]


def send_notification_emails(run_id: str) -> None:
    """Send a notification email to every key-user after publishing.

    Requires credentials: MS_GRAPH_* (see .env.example).
    """
    raise NotImplementedError(
        "TODO: use Microsoft Graph to send per-user notifications. "
        "See CLAUDE.md — NEVER rules (approval required before sending)."
    )
