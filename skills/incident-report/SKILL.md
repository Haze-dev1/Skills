---
name: incident-report
description: Help anyone document a bug, outage, or workflow failure from a plain-language account. Verify the symptom through screen control or other available evidence and write a report developers can investigate and use to verify a fix.
---

# Write an incident report

Turn any person's account into a Markdown report a developer can use to locate the failure, investigate its cause, and verify a fix. A plain-language description is enough to start. Organize the report with the bundled [report template](assets/report-template.md). Resolve that file relative to this skill folder.

## Start from what the reporter has

1. Read the reporter's notes and any supplied evidence you can access. Pull out the user's goal or operational context, affected service or workflow, setup, actions, expected behavior, actual behavior, and impact. Include the exact input or error when it helps reproduce the problem. Record the observed time and timezone and any relevant build, deployment, or configuration.
2. Write a first draft as soon as the symptom is clear, even if the reporter only has a sentence. Use `Unknown` or `Pending` where appropriate. If a gap would prevent someone from reproducing or locating the incident, ask up to two targeted questions alongside the draft. Start with details the reporter can readily recall or share, such as what they clicked just before it happened, when it happened, or an error they saw. Ask what was affected and what went wrong if there is too little information to identify the symptom.

## Verify the reported behavior

1. Treat the account as the starting point. When the affected app or page is accessible through screen control or browser tools, inspect it directly. Start with the current screen if it already shows the issue. When a rerun is safe, follow the reporter's shortest path and compare the expected result with what appears. Try a working comparison case if it helps isolate where the behavior changes.
2. Inspect only the relevant app, workspace, or records. If replay would send something, modify real data, or disrupt service, use a safe test environment if available or inspect existing evidence. When direct access is unavailable, check screenshots, recordings, transcripts, logs, or traces and correlate them with the reporter's actions and timestamps.
3. Record the result as `Reproduced`, `Observed in evidence`, `Not reproduced`, or `Reported only`. Include the steps or evidence you checked, the environment, and any material differences from the original account. Keep a confirmed symptom distinct from a suspected cause. If verification is unavailable or inconclusive, still deliver the draft and state the next useful check.

## Make the handoff actionable

- Lead with the user-visible outcome and its impact. Use counts or durations only when the notes or evidence support them. Include the sample size or scope when known. Use the team's severity scheme if provided, or explain the impact and leave severity provisional or unknown.
- Tie important claims to the relevant evidence. Say whether each finding is confirmed, inferred, or unknown. A screenshot can establish UI behavior. Code from a different revision can suggest a cause. Record the affected build or deployment and source revision separately when their match is unknown. Attach or link only evidence the intended readers can access. Use a redacted excerpt or safe locator when the original contains secrets or private content.
- For a multi-step workflow, identify where the expected behavior first diverged. Trace the request, intermediate actions, and final outcome as far as the evidence allows. An internal success signal can coexist with a failed delivery or other user-visible failure.
- Record any workaround or fix already tried and its observed result. For a service disruption, include when the impact started, when it was detected, and when service recovered, if known. Point developers to the next concrete diagnostic step using the available evidence, such as tracing the failing request or comparing it with a working case. Suggest a fix only when the findings support it. Leave the owner unassigned if there is no named owner or team.
- Give the original flow an observable pass condition. Add a regression check when a related behavior needs protection. Record the tested build or version and scope for any retest. Mark an unrun check pending and reserve closure for verified behavior in the affected flow or an explicit closure decision.

## Deliver the report

Use a title that names the symptom and keep the body proportional to the incident. A short report can omit the timeline and evidence appendix. For a retest, update the existing report when the reporter supplies it. Keep earlier evidence and add the new result with its date and version.

Save to the requested location. Otherwise use the workspace's `incident-reports/` folder if it exists, or return the Markdown in chat. For saved reports, use `YYYY-MM-DD-short-symptom.md` when the first observation date is known. Use `undated-short-symptom.md` when it is unknown. Preserve existing files and use a distinct filename if the path is taken by another incident.

Return the report or link to it, with any remaining information needed for triage. Creating the report is the default scope. Filing or posting it requires a request to do so.
