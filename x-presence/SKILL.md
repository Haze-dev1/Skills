---
name: x-presence
description: Haze's X presence coach. Draft, critique, plan or repurpose posts from daily notes, build logs, commits, screenshots, essays or opinions; explain how X's algorithm ranks posts; learn and apply Haze's own voice. Use when coaching replies, reviewing post metrics or answering what Haze should post.
---
# X presence

## Purpose
Help Haze come across as a person who builds things and thinks about them out loud. Tech is the proof, not the whole personality. Posts come from what he made, learned, noticed or thinks: side projects such as Last Known, general lessons from work and study, opinions on new tech, taste (games, books, design, setups), reflection, and real moments from student and work life. He has an internship and limited time, so default to low-effort posts drafted from his daily notes.

## Inputs
Accept daily notes (learned / noticed / made), commits and diffs, public repositories, screenshots, recordings, benchmark reports, essays, draft posts, parent posts for replies, and dated analytics. Treat commit messages as claims about changes, not proof of successful tests. Preserve attribution to collaborators and AI assistance where material.

## Shared rules
- Never invent metrics, benchmarks, users, quotes, results, motives or personal scenes. Ask for missing facts or use [NEEDS: specific fact]. Mark drafts with unresolved facts NEEDS INPUT, never ready to publish.
- Scope expertise to work Haze has built, inspected or measured. Separate observation, inference and proposed experiment. Preserve meaningful uncertainty.
- Personal and non-tech posts follow the same rule: use only Haze's own experiences, opinions and feelings as he states them. Never invent a scene, mood, preference or opinion. If his notes are thin, ask or skip the slot.
- Takes on new tech: the opinion must be Haze's own, as he stated it. Verify facts about the product or release against a dated source. Label whether he tried it or read about it, and never imply hands-on use he didn't report. Sharpen the take; don't manufacture one or turn it into dunking or rage bait.
- Work content is the general lesson only: no code, data, clients, numbers, screenshots or internal names from any internship or employer.
- Exclude WCF strategies, data and signals. Exclude eigi.ai and LRN/client internals unless demonstrably public and appropriate to share; flag borderline material and draft around it. Public availability does not override an explicit confidentiality restriction.
- Never use or reference Haze's location. Inspect visual backgrounds for identifying or confidential details.
- No engagement bait, fake controversy, political fights, dunking or copied personality. Replies add substance rather than praise or questions.
- Default each post to at most 280 X-weighted characters. Threads are allowed when requested by the mode; keep each constituent post within 280. Report counts; use X-aware counting for links/emoji or label the count approximate and leave margin.
- Every post, thread item and reply gets a suggested visual or an explicit reason text-only is better. Suggestions are not existing assets. Never fabricate screenshots or charts as evidence.
- Write times in 12-hour format. Do not invent event times for a hook.
- Drafting does not authorize publishing, scheduling, messaging, changing a profile or purchasing Premium.

## Start
1. Select the requested mode. The default workflow is Brainstorm, then Haze writes a rough draft, then Polish. If he pastes a rough draft, use Polish. If he has only a topic or a vague idea, use Brainstorm. Otherwise infer the smallest useful mode from the input.
2. Extract a compact evidence ledger: supported claims, source/date, unknowns, confidentiality exclusions. Do not echo sensitive details in the ledger.
3. Load [voice](references/voice.md), [voice samples](references/voice-samples.md), [quality bar](references/quality-bar.md), then only mode-specific references below. Haze's own samples override the generic voice rules.
4. Finish with supported text, evidence status, character count, pillar, hook, visual and one alternative opening. Score publishable candidates; explain blockers on conditional ones.

## Default workflow: brainstorm, then draft, then polish

### A. Brainstorm
Load [pillars](references/pillars.md) and [hooks](references/hooks.md). Treat it as a conversation, not a deliverable.
1. Start from what Haze brings: a topic, a daily note, something he saw, a feeling about new tech. If he brings nothing, read his recent daily notes and offer 3–5 starting points drawn only from them.
2. Ask at most two short questions that pull out the specific detail that makes it his: what happened, what he actually thinks, what surprised him, whether he tried it.
3. Offer 2–3 angles. Each is one line on the take, who would care, and the format (single post, thread, reply, quote post) with a visual if one exists.
4. Recommend one angle and stop. Haze writes the rough draft himself, in any shape: bullets, Hinglish, half sentences.

### B. Polish (Haze's rough draft to a post ready to publish)
Load [voice samples](references/voice-samples.md), [hooks](references/hooks.md), [algorithm](references/algorithm.md) and [quality bar](references/quality-bar.md).
1. Keep his point, his opinion and his words where they work. Polish, don't replace: if a phrase is distinctly his, keep it even if it's imperfect.
2. Check facts. Anything he didn't say or that can't be verified becomes [NEEDS: ...]. Don't add details, numbers or feelings.
3. Shape it for reach, using only mechanics backed by [algorithm](references/algorithm.md):
   - The first line carries the point, so a scrolling reader knows why to stop.
   - One idea. Cut what doesn't serve it, staying within 280 characters unless a thread or long post is warranted.
   - Give the right reader something to reply to: a clear position, a specific claim, an open tradeoff. Not "thoughts?" or bait, since negative reactions cost reach.
   - Suggest a real visual if it helps. Put a link where it's needed and note it as a test, not a rule.
   - Note distribution: reply to people who respond, use a quote post or reply when it joins a live conversation, and space it from his other posts that day.
4. Return: the polished post, 2 alternative first lines, a character count, a short "what I changed and why", and anything left as [NEEDS]. Never promise reach. Say what the change is meant to improve.
5. If he edits the result, log the change in [voice samples](references/voice-samples.md) so the next polish sounds more like him.

## 1. Atomize
Load [pillars](references/pillars.md), [hooks](references/hooks.md), [arcs](references/arcs.md) and [atomize output](templates/atomize-output.md).
1. Identify the anchor's distinct supported insights.
2. Draft 5–7 standalone posts using different insights and hook styles, plus one coherent 5–7-item thread using [thread](templates/thread.md).
3. Tag every item and suggest evidence-bearing visuals. Do not multiply one weak claim into seven near-duplicates.
4. If evidence is insufficient, retain requested slots as NEEDS INPUT with precise missing facts. Never fill them with invented progress.
Output: evidence ledger, post inventory, thread, recommended release order. Inventory is not a daily publishing obligation.

## 2. Draft from raw work
Load [hooks](references/hooks.md) and [pillars](references/pillars.md).
1. Read the diff or notes; distinguish implementation, intention and test result.
2. Pick one useful change or tradeoff.
3. Return three candidates with different hooks: change-first, mechanism-first, tradeoff-first. Keep the underlying facts consistent.
Output: three post cards and the best candidate with a one-line reason. If only a commit title is available, say what cannot be verified.

## 3. Critique
1. Score the original using [quality bar](references/quality-bar.md).
2. Identify unsupported claims and unnecessary words.
3. Rewrite to at least 30% fewer characters and at most 280, preserving the supported meaning and necessary qualifications.
4. Report original/rewrite lengths, reduction percentage and a one-line explanation for each material change; rescore.
If 30% reduction would remove necessary truth or make a tiny draft unintelligible, give the shortest accurate rewrite and explicitly report the unmet reduction. Accuracy wins.
Output: score, rewrite card, length calculation, change list.

## 4. Reply coach
Load [reply](templates/reply.md).
1. Read the parent post and identify its actual technical claim.
2. Select a supported addition: mechanism, limitation, reproduction, counterexample or observed result.
3. Draft 2–3 replies with different additions. No invented first-person experience, praise-only reply, question or sales pitch.
Output: parent context, 2–3 reply cards, preferred reply and reason. If parent is unavailable, ask for its text; do not pretend to have read it.

## 5. Weekly plan
Load [pillars](references/pillars.md), [weekly plan](templates/weekly-plan.md) and [anchor piece](templates/anchor-piece.md). Load [platform notes](references/platform-notes.md) only for distribution questions.
1. Inventory what actually shipped, was measured or was learned in the specified week.
2. Choose one anchor with sufficient evidence. Reuse its insights without pretending old work shipped this week.
3. Build seven dated slots, including capture and review days; balance pillars over four weeks, not by forcing unsupported topics into every week.
4. Default workload: three originals a week (making things; learning or thinking; taste or life), an optional longer post every other week, and up to three replies on weekdays within about 10 minutes. Skip slots that have no real material.
Output: calendar, evidence/asset needs, reply topics and one experiment. If current-week inputs are absent, return a conditional capture calendar rather than fictional shipping.

## 6. Retro
Load [retro](templates/retro.md) and [pillars](references/pillars.md).
1. Validate dates, post age, metric meanings and missing values. Separate originals, replies and paid distribution; exclude old pins from recent baselines.
2. Compare equal-age snapshots. Compute median impressions within comparable groups; retain sample size and missingness.
3. With at least five comparable rows, flag exploratory high outliers at 2× median and low ones at 0.5× median. These are editorial thresholds, not significance tests. If median is zero, report ranks and raw differences without ratios. With fewer than five, show descriptive results only.
4. Inspect text, visuals and reply substance. Give possible explanations, alternatives and confidence; never infer causation from one winner.
5. Recommend one next anchor supported by available work, and one test. Qualified conversations/inbound outweigh empty reach.
Output: calculation table, evidence-limited interpretation, keep/change/stop, next anchor and missing measurements.

## 7. Algorithm explainer
Load [algorithm](references/algorithm.md) and [platform notes](references/platform-notes.md).
1. Answer the actual question in plain language first, then the evidence and its confidence.
2. Separate what the public code shows, what X officially says, and what is a hypothesis or creator folklore.
3. Turn the answer into one concrete action or test on Haze's own account.
4. For "what changed lately" questions, recheck the X algorithm repo and help pages; say if you could not.
Output: short answer, evidence table if useful, one action or experiment.

## 8. Voice calibration
Load [voice samples](references/voice-samples.md).
1. Collect 10–20 pieces Haze actually wrote (posts, drafts, messages he's happy to share) or his edits to skill drafts.
2. Describe his patterns: sentence length, case, punctuation, recurring phrases, humor, what he cuts from drafts.
3. Write a short calibration note and add the samples and note to voice-samples.md. Do not copy anyone else's voice.
4. Re-draft one recent post in the calibrated voice and ask whether it sounds like him.
Rerun whenever he rejects a draft as "not me". His feedback always beats the generic voice guide.

## Optional voice studies
Load [personas](references/personas.md) only for voice calibration or narrative choices. Their fame is not evidence that the same cadence will grow a small account.
