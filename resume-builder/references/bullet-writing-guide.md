# Bullet Writing Guide

Sources: Google's XYZ formula (Laszlo Bock), Harvard Career Services, Columbia STAR method, r/EngineeringResumes wiki.

This file is the single authority for bullet wording, verbs, quantification, domain context, and tense. Layout rules (bullet counts per role, dates, section names) live in `format-and-structure.md`.

---

## The XYZ formula

**Accomplished [X] as measured by [Y] by doing [Z].**

- X: the accomplishment, opening with an action verb
- Y: a measurable result (metric, percentage, scale, count)
- Z: how it was done (technologies, methods, design choices)

In practice the working shape is: **action verb + what was done + domain and technical context + result.** The order of Y and Z can flip if the sentence reads better.

| Weak | Strong |
|---|---|
| Responsible for developing web applications for the company | Developed fintech web applications for credit management and transaction processing using React and NestJS, serving 50K+ active users |
| Worked on database optimization | Cut query latency 30% through schema redesign and targeted indexes, preventing overloads on services handling millions of daily requests |

## STAR, condensed

When an accomplishment needs its context to land, compress Situation, Task, Action, Result into one or two lines:

> Refactored a legacy monolith into independently deployable modules, applying SOLID principles and clear service boundaries, which let 3 teams ship without coordinating releases

## Quantification

### With real numbers
Use them directly, as digits: 8, not "eight"; 30%, not "thirty percent".

### Without exact numbers
Use honest scale indicators the user can defend in an interview:
- Volume: millions of daily requests, 10K+ records per day
- Team: team of 5, 3 cross-functional teams
- Scope: across 4 services, 12 business modules
- Frequency: daily deployments, weekly releases
- Context: B2B and B2C, enterprise clients, regulated data

### Finding numbers the user forgot they had
Ask targeted questions rather than "any metrics?":
- How many users, requests, records, or transactions did it handle?
- What was slow, broken, or manual before, and what was it after?
- How many people used, reviewed, or depended on the work?
- How long did something take before and after (build time, report time, onboarding time)?
- What did it replace, and was that retired?

### Never invent
A number the user cannot explain in an interview is worse than no number. If a bullet clearly wants a metric the user has not supplied, write a bracketed placeholder (`reduced build time by [X%]`) and list it at delivery.

### Quantification is broader than numbers
Specific technologies instead of categories, the kind of system (credit management, not "web application"), data sensitivity (PII, financial, medical), the industry, and integration complexity (payment gateways, SAP, government APIs) all make a bullet concrete.

## Domain context: the highest-leverage edit

Adding domain context to each role is usually the single biggest improvement to a resume, because it tells a recruiter "this person already understands our kind of business."

| Generic | Domain-rich |
|---|---|
| Developed web applications using React and NestJS | Developed fintech applications for credit management, card issuance, payment links, and transaction processing using React and NestJS under Hexagonal Architecture and DDD |

Domain descriptors to reach for:
- Fintech and trading: credit management, payment processing, transaction systems, market data, order execution, backtesting, risk
- Legaltech: document management, e-signatures, compliance, regulatory validation
- Security: access control, identity verification, audit trails, monitoring
- Logistics: cargo tracking, inventory, dispatch, fleet management
- Healthcare: patient records, clinical systems, HIPAA-regulated data
- E-commerce: catalogs, checkout, payment integration, fulfillment
- Industrial: equipment tracking, operations logging, SAP integration
- Energy: upstream and midstream operations, asset monitoring, field data

## Action verbs

### Use these
- Technical: Analyzed, Architected, Automated, Built, Configured, Debugged, Deployed, Designed, Developed, Implemented, Integrated, Migrated, Optimized, Profiled, Published, Refactored, Scaled, Standardized, Streamlined, Tested
- Leadership: Coordinated, Defined, Delegated, Directed, Established, Led, Managed, Mentored, Prioritized, Supervised
- Analysis: Assessed, Audited, Diagnosed, Evaluated, Identified, Investigated, Resolved, Troubleshot, Validated
- Communication: Consulted, Documented, Facilitated, Presented, Translated (business needs into technical requirements)
- Impact: Accelerated, Achieved, Cut, Delivered, Eliminated, Expanded, Improved, Increased, Reduced, Strengthened

Vary the opening verb across bullets; the same verb three times in one role reads as filler.

### Avoid: inflated verbs
The r/EngineeringResumes wiki flags these as vague or overwrought. Some career centers list a few of them as positive; this skill follows the wiki because plain verbs scan faster and sound more credible:

amplified, conceptualized, crafted, elevated, employed, engaged, engineered, enhanced, ensured, fostered, headed, honed, innovated, leveraged, mastered, orchestrated, perfected, pioneered, revolutionized, spearheaded, transformed, utilized

Plain replacements: Built (for engineered or crafted), Led (for spearheaded, headed, orchestrated), Improved (for enhanced or elevated), Used or Applied (for leveraged or utilized), Created or Introduced (for pioneered or innovated).

### Never: passive openers

| Opener | Problem | Replace with |
|---|---|---|
| Responsible for | Describes a duty, not an achievement | The specific verb: Developed, Led, Managed |
| Helped / Assisted | Shrinks the contribution | Co-developed, Contributed to, Supported |
| Worked on | Says nothing about action | Built, Implemented, Developed |
| Handled | Generic | Managed, Processed, Resolved |
| Participated in / Was involved in | No ownership | Contributed to, Co-led, or describe the exact part |

## Bullet mechanics

- 1 to 2 lines, one sentence; split anything reaching 3 lines.
- No period at the end; bullets are fragments, not sentences.
- No personal pronouns: I, me, my, we, our, us.
- Digits for numbers.
- No orphan line holding only 1 to 4 words; tighten the wording so it fits on one line or fills the second.
- No hyphenated word-wrap, no sub-bullets.
- Minimize apostrophes, ampersands, and slashes.
- Cut adjectives and adverbs that assert rather than show: excellent, innovative, strategically, successfully, independently, various.
- Spell out an acronym on first use unless it is universal in the target field (API, SQL, AWS need no expansion).
- Order bullets within a role from most relevant to the target job to least.

### Tense
- Past roles: past tense throughout.
- Current role: present tense or past tense, but one choice for the whole role. Past tense for completed accomplishments inside a current role is conventional and never wrong.

### Content priority within a role
1. Domain-specific accomplishments (industry, system, data)
2. Architecture and design decisions
3. Measurable impact
4. Leadership and collaboration
5. Stack details (also carried by the technologies line)

## Never include

Personal pronouns, "responsible for", paragraph prose, self-assessment ("fast learner", "passionate", "excellent communicator"), obvious skills (Microsoft Office, email), salary, reasons for leaving, negative framing of failures or conflicts, unexplained internal acronyms or codenames, buzzwords without substance ("synergy", "paradigm shift").

## Spanish action verbs

First-person preterite, with correct accents:

- Técnicos: Automaticé, Construí, Configuré, Depuré, Desplegué, Diseñé, Desarrollé, Implementé, Integré, Migré, Optimicé, Programé, Refactoricé, Escalé, Estandaricé
- Liderazgo: Coordiné, Definí, Dirigí, Establecí, Lideré, Gestioné, Supervisé
- Impacto: Aceleré, Logré, Incrementé, Reduje, Mejoré, Eliminé, Fortalecí

For architecture work, write "Diseñé la arquitectura de..." rather than the anglicism "Arquitecté".
