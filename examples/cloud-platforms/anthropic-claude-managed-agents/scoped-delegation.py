"""Starter scoped-delegation example for a Claude-style managed agent design."""


def classify_specialist(scoped_context: dict) -> dict:
    return {
        "category": "refund-request",
        "confidence": 0.88,
    }


def drafting_specialist(scoped_context: dict) -> dict:
    return {
        "draft": f"Draft a refund-oriented response for ticket {scoped_context['ticket_id']}."
    }


def parent_agent(full_context: dict) -> dict:
    classification = classify_specialist(
        {
            "ticket_id": full_context["ticket_id"],
            "summary": full_context["summary"],
        }
    )

    draft = drafting_specialist(
        {
            "ticket_id": full_context["ticket_id"],
            "category": classification["category"],
        }
    )

    return {
        "ticket_id": full_context["ticket_id"],
        "classification": classification,
        "draft": draft,
    }