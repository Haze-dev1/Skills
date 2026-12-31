# [User-visible failure]

| Field | Detail |
| --- | --- |
| Observed | [Date or time window and timezone, e.g. IST (UTC+05:30)] |
| Affected area | [Service, product area, or workflow] |
| Environment | [Relevant platform, version or deployment, and configuration. List a source revision separately if its match to the affected build is unknown.] |
| Severity | [Impact rating and one reason. Mark a preliminary rating as provisional.] |
| Status | [Open / Mitigated / Fix shipped, verification pending / Closed. Include a date for a status change.] |

## Summary and impact

[In a few sentences, say what the user tried, what failed, and what it cost or blocked. Give the measured scope and denominator when available. State any material limits on the count or affected scope.]

## Expected and actual behavior

| Case | Expected | Observed |
| --- | --- | --- |
| [Original user flow] | [Intended user-visible outcome] | [Actual outcome and decisive evidence link] |

## Reproduction and evidence check

[List the minimum setup and steps, then state what to observe. Include the exact input when it matters. Record what was checked, how it was checked, and the result (Reproduced / Observed in evidence / Not reproduced / Reported only). Note any material difference from the reporter's environment and include a working comparison if it helps. If there are no known reproduction steps, give the time window and a request ID, task ID, or log reference that lets someone find the event.]

### Timeline (optional)

| Time ([timezone]) | Event | Evidence |
| --- | --- | --- |
| [Timestamp] | [Action and result] | [Transcript, event, or log reference] |

## Findings

[Describe where the failure occurs and how it produces the observed result. Mark each material finding as confirmed, inferred, or unknown. Cite runtime evidence and source references at the reviewed revision. Add contributing factors or open questions when they affect the handoff.]

## Mitigation and follow-up

[Record any workaround or change already applied, its scope, and the result observed so far. Label an untested workaround as proposed.]

| Next action | Owner | Status or tracking link |
| --- | --- | --- |
| [Specific change or next investigation] | [Person, team, or unassigned] | [Proposed / in progress / shipped, plus issue or PR if available] |

## Fix verification

| Scenario | Pass condition | Result and evidence |
| --- | --- | --- |
| Original reproduction | [Observable outcome in the affected workflow] | [Pending / Pass / Fail; record date, build or revision, and evidence for a run] |
| [Relevant control or regression] | [Behavior that must still work] | [Result or pending] |

[Record the check that supports closure or the explicit closure decision. If only a narrower check ran, such as a unit test or an isolated component check, record the remaining workflow or recovery check.]

## Evidence (optional)

[Link to supporting screenshots, logs, metrics, traces, transcripts, or retest notes. Give each item a timestamp, ID, or source revision where useful. Keep sensitive values out of shared excerpts.]
