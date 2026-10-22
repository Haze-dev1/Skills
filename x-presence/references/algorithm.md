# How X's For You feed works (plain-language explainer)
Snapshot from X's public code at commit e4dcedd (dated 3 Sep 2026) and X Help Center pages, checked 2026-10-13. Full sourced research: `research/algorithm.md` in the XPresence project. Recheck the repo and help pages before answering "what changed recently" questions.

## The pipeline in five steps
1. **Find candidates.** Posts come from accounts the viewer follows, plus out-of-network discovery based on similar interests and communities.
2. **Predict reactions.** A model predicts, for this specific viewer, how likely they are to like, reply, repost, quote, share, click the post, profile, link or photo, watch, dwell, follow the author, or react negatively (not interested, mute, block, report, scroll past fast).
3. **Score.** Those predictions are combined with weights. Published defaults include reply 5, quote 5, follow-author 4, repost 1, like 0.6, link-open 0.2, and negative weights for bad reactions. These weights apply to *predicted probabilities*, not public counts, so "a reply is worth 10 likes" is a misreading.
4. **Adjust.** Repeated posts from the same author decay, out-of-network posts are adjusted, and there is a new-author boost. Replies between mutual followers got a boost in a July 2026 experiment (20, later 15).
5. **Rerank and filter.** A reranker orders the feed. Safety and eligibility filters can keep a post on the profile and visible to followers while excluding it from recommendations.

## What this means in practice
| Question | Evidence says | Do this |
|---|---|---|
| What gets reach? | Posts that the right viewers are predicted to reply to, share, dwell on or follow from | Write for a specific reader who cares; give them something to respond to |
| Are replies valuable? | Reply and quote are among the highest weights; reply ordering uses relationships | Substantive replies in relevant conversations, and answer people who reply to you |
| Do links kill reach? | Public code has a *positive* link-open weight; no universal penalty is shown, though other filters may exist | Include a link when it matters; test link-in-post versus link-in-reply on your own posts |
| Do images or video get a boost? | Media interactions are modeled; no automatic format boost is shown | Use a visual when it shows something real |
| Threads or long posts? | No ranking bonus is shown | Use length when the idea needs it |
| Does Premium boost reach? | Officially gives reply prioritization by tier; no guaranteed feed boost | A feature choice, not a growth guarantee |
| Best time and frequency? | No universal answer; personalization uses viewer time context; author-diversity decay penalizes bursts | Space posts out; test your own timing |
| Negative signals? | Mutes, blocks, "not interested" and fast scroll-pasts carry negative weight | Bait and rage posts can cost reach with the people you want |

## What it can't tell you
The repo omits parts of production, live experiments and telemetry. Treat any "algorithm hack" not traceable to the code or official pages as a hypothesis. Haze's own analytics, compared at the same post age with medians, beat any general rule.
