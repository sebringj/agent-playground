"""Starter supervisor-collaborator pattern for an AgentCore-style design."""

from __future__ import annotations


def classify_ticket(payload: dict) -> dict:
    return {
        "category": "billing",
        "severity": "medium",
        "confidence": 0.91,
    }


def draft_reply(payload: dict) -> dict:
    return {
        "draft": f"Prepared reply for ticket {payload['ticket_id']} in category {payload['category']}."
    }


def supervisor(task: dict) -> dict:
    if "ticket_id" not in task or "summary" not in task:
        raise ValueError("Missing required task fields")

    classification = classify_ticket(
        {
            "ticket_id": task["ticket_id"],
            "summary": task["summary"],
            "session_id": task.get("session_id"),
        }
    )

    reply = draft_reply(
        {
            "ticket_id": task["ticket_id"],
            "category": classification["category"],
            "severity": classification["severity"],
        }
    )

    return {
        "ticket_id": task["ticket_id"],
        "classification": classification,
        "draft_reply": reply["draft"],
    }