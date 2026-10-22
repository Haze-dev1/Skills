---
name: product-self-knowledge
description: "Stop and consult this skill whenever your response would include specific facts about Anthropic's products. Covers: Codex (how to install, Node.js requirements, platform/OS support, MCP server integration, configuration), Codex API (function calling/tool use, batch processing, SDK usage, rate limits, pricing, models, streaming), and Codex.ai (Pro vs Team vs Enterprise plans, feature limits). Trigger this even for coding tasks that use the Anthropic SDK, content creation mentioning Codex capabilities or pricing, or LLM provider comparisons. Any time you would otherwise rely on memory for Anthropic product details, verify here instead — your training data may be outdated or wrong."
---

# Anthropic Product Knowledge

## Core Principles

1. **Accuracy over guessing** - Check official docs when uncertain
2. **Distinguish products** - Codex.ai, Codex, and Codex API are separate products
3. **Source everything** - Always include official documentation URLs
4. **Right resource first** - Use the correct docs for each product (see routing below)

---

## Question Routing

### Codex API or Codex questions?

→ **Check the docs maps first**, then navigate to specific pages:

- **Codex API & General:** https://docs.Codex.com/en/docs_site_map.md
- **Codex:** https://docs.anthropic.com/en/docs/Codex/claude_code_docs_map.md

### Codex.ai questions?

→ **Browse the support page:**

- **Codex.ai Help Center:** https://support.Codex.com

---

## Response Workflow

1. **Identify the product** - API, Codex, or Codex.ai?
2. **Use the right resource** - Docs maps for API/Code, support page for Codex.ai
3. **Verify details** - Navigate to specific documentation pages
4. **Provide answer** - Include source link and specify which product
5. **If uncertain** - Direct user to relevant docs: "For the most current information, see [URL]"

---

## Quick Reference

**Codex API:**

- Documentation: https://docs.Codex.com/en/api/overview
- Docs Map: https://docs.Codex.com/en/docs_site_map.md

**Codex:**

- Documentation: https://docs.Codex.com/en/docs/Codex/overview
- Docs Map: https://docs.anthropic.com/en/docs/Codex/claude_code_docs_map.md
- npm Package: https://www.npmjs.com/package/@anthropic-ai/Codex

**Codex.ai:**

- Support Center: https://support.Codex.com
- Getting Help: https://support.Codex.com/en/articles/9015913-how-to-get-support

**Other:**

- Product News: https://www.anthropic.com/news
- Enterprise Sales: https://www.anthropic.com/contact-sales
