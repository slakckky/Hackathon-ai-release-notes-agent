"""
Audit logger for the Release Notes SuccessFactors agent.

Writes one JSON line per event to ``logs/run-YYYY-MM-DD.jsonl``.
Events and logging moments are defined in CLAUDE.md — Audit trail.
"""

from __future__ import annotations

import enum
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

_LOG_DIR = Path("logs")


class AuditEvent(str, enum.Enum):
    """Events mandated by CLAUDE.md — Audit trail."""

    RELEASE_NOTES_DETECTED = "release_notes_detected"
    DOCUMENTATION_RETRIEVED = "documentation_retrieved"
    TEXT_EXTRACTED = "text_extracted"
    CONFIGURATION_EXTRACTED = "configuration_extracted"
    COMPARISON_COMPLETED = "comparison_completed"
    POWERPOINT_GENERATED = "powerpoint_generated"
    IT_CONSULTANT_REVIEWED = "it_consultant_reviewed"
    PUBLISHED_TO_SHARENET = "published_to_sharenet"
    NOTIFICATION_EMAIL_GENERATED = "notification_email_generated"
    NOTIFICATION_EMAILS_SENT = "notification_emails_sent"


def log_event(
    run_id: str,
    event: AuditEvent,
    status: str,
    details: dict[str, Any] | None = None,
    duration_ms: int | None = None,
) -> None:
    """Append a single audit entry to the current day's log file."""
    _LOG_DIR.mkdir(parents=True, exist_ok=True)
    entry: dict[str, Any] = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "run_id": run_id,
        "event": event.value,
        "status": status,
        "details": details or {},
    }
    if duration_ms is not None:
        entry["duration_ms"] = duration_ms

    log_file = _LOG_DIR / f"run-{datetime.now(timezone.utc).strftime('%Y-%m-%d')}.jsonl"
    with log_file.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
