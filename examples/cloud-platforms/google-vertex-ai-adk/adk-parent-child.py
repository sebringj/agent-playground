"""Starter parent-child handoff example for a Vertex AI ADK style design."""

from dataclasses import dataclass


@dataclass
class TicketState:
    ticket_id: str
    summary: str
    category: str | None = None
    draft_reply: str | None = None


def classify_child(state: TicketState) -> TicketState:
    state.category = "support"
    return state


def draft_child(state: TicketState) -> TicketState:
    state.draft_reply = f"Reply draft for {state.ticket_id} in category {state.category}."
    return state


def parent_agent(ticket_id: str, summary: str) -> TicketState:
    state = TicketState(ticket_id=ticket_id, summary=summary)
    state = classify_child(state)
    state = draft_child(state)
    return state