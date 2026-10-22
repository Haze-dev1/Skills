---
name: ticket-groomer
description: "Use when Rashmin gives a rough bug or feature description and wants it turned into a well-formed Linear/Jira ticket with acceptance criteria, priority, and labels."
---

# Ticket Groomer

Turn a rough description into a ready-to-file ticket.

## Output structure
- **Title** — concise, action-oriented (e.g. "Fix: checkout fails on Safari for guest users")
- **Description** — context and the problem, in 2-4 sentences
- **Acceptance criteria** — checklist format, testable conditions for "done"
- **Priority suggestion** — Urgent/High/Medium/Low with a one-line rationale
- **Suggested labels/team** — infer from content (bug vs feature, affected area) when the workspace structure is known; otherwise suggest generic labels and ask

## Rules
- If severity/impact isn't clear from the description, ask a single clarifying question (e.g. "does this block all users or a subset?") before assigning priority — don't guess on priority silently.
- When Linear tools are available, offer to create the ticket directly in the relevant project after Rashmin confirms the draft — don't create it unprompted.
- Keep acceptance criteria testable and specific — avoid vague criteria like "works correctly."