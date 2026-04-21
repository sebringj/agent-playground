"""Starter lightweight handoff example for a Swarm-style design."""


def triage_agent(context_variables: dict) -> tuple[str, dict]:
    context_variables["category"] = "account-access"
    return "reply_agent", context_variables


def reply_agent(context_variables: dict) -> dict:
    return {
        "draft": (
            f"Reply to ticket {context_variables['ticket_id']} "
            f"for category {context_variables['category']}."
        )
    }


def run(ticket_id: str, summary: str) -> dict:
    next_agent, context = triage_agent(
        {
            "ticket_id": ticket_id,
            "summary": summary,
        }
    )
    if next_agent != "reply_agent":
        raise RuntimeError("Unexpected handoff")
    return reply_agent(context)