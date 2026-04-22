"""
Orchestration entry point for the Release Notes SuccessFactors agent.

Runs the full workflow described in CLAUDE.md:
    1. Detect and scrape new release notes.
    2. Parse the raw release notes into structured objects.
    3. Extract current configuration documentation.
    4. Compare release notes against the configuration using Azure OpenAI.
    5. Generate a PowerPoint presentation.
    6. Wait for IT consultant approval.
    7. Publish the approved PowerPoint to ShareNet.
    8. Send notification emails to key-users.

Every step is wrapped in audit logging. Errors allowed by the self-recovery
rules in CLAUDE.md are retried inside the relevant module; configuration
extraction errors are escalated.
"""

from __future__ import annotations

import uuid
from datetime import datetime, timezone

from src.audit.logger import AuditEvent, log_event
from src.comparison.analyzer import compare_release_notes_with_configuration
from src.configuration.extractor import extract_current_configuration
from src.powerpoint.generator import generate_powerpoint
from src.publishing.mail import send_notification_emails
from src.publishing.sharenet import publish_to_sharenet
from src.release_notes.parser import parse_release_notes
from src.release_notes.scraper import scrape_release_notes


def run() -> None:
    """Execute one end-to-end run of the agent workflow."""
    run_id = f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{uuid.uuid4().hex[:6]}"

    raw_notes = scrape_release_notes(run_id)
    log_event(run_id, AuditEvent.RELEASE_NOTES_DETECTED, "success", {"count": len(raw_notes)})

    parsed_notes = parse_release_notes(raw_notes, run_id)
    log_event(run_id, AuditEvent.TEXT_EXTRACTED, "success", {"count": len(parsed_notes)})

    configuration = extract_current_configuration(run_id)
    log_event(
        run_id,
        AuditEvent.CONFIGURATION_EXTRACTED,
        "success",
        {"documents": len(configuration)},
    )

    impact = compare_release_notes_with_configuration(parsed_notes, configuration, run_id)
    log_event(
        run_id,
        AuditEvent.COMPARISON_COMPLETED,
        "success",
        {"changes_identified": len(impact)},
    )

    deck_path = generate_powerpoint(impact, run_id)
    log_event(run_id, AuditEvent.POWERPOINT_GENERATED, "success", {"path": str(deck_path)})

    # TODO: Block here for IT consultant approval before proceeding.
    # CLAUDE.md — Approval flow: only publish after approval.
    approved = False
    log_event(
        run_id,
        AuditEvent.IT_CONSULTANT_REVIEWED,
        "pending",
        {"note": "approval workflow not yet implemented"},
    )
    if not approved:
        return

    publish_to_sharenet(deck_path, run_id)
    log_event(run_id, AuditEvent.PUBLISHED_TO_SHARENET, "success", {})

    send_notification_emails(run_id)
    log_event(run_id, AuditEvent.NOTIFICATION_EMAILS_SENT, "success", {})


if __name__ == "__main__":
    run()
