---
name: ai-search-visibility
description: Audit and improve how products, companies, and developer tools are discovered, cited, recommended, and accurately used by AI search engines and coding agents. Use when doing GEO/AEO, LLM visibility or share-of-voice audits, AI search competitor research, citation-gap analysis, branded hallucination checks, AI referral measurement, or SDK/API discoverability and agent onboarding tests.
---

# AI Search Visibility

Measure actual AI answers and developer-agent outcomes before changing content. Search rankings, crawler access, citations, mentions, recommendations and conversions are different evidence layers.

## Scope and boundaries

- Use `seo-dynamic-web` for general indexing, canonicals, localization and rendering implementation; this skill owns AI answer experiments, source attribution, brand accuracy and agent usability.
- Establish product truth (canonical name, offerings, pricing, limits, geography, competitors, official URLs, SDK versions). Obtain permission and budget before paid runs, external outreach, production publishing or sensitive integrations.
- Default to a read-only baseline. Make scoped repo changes only when authorized. Never fabricate observations or promise placements; do not buy fake mentions, seed deceptive reviews, manipulate third-party sites or bypass crawler/access controls.

## 1. Build a real query panel

1. Gather natural-language questions from customer calls, support tickets, search queries, review discussions, Reddit and sales objections where available. Redact private data. Mark synthetic prompts as such.
2. Group by persona, budget, country/language, use case and intent: discovery, alternatives, comparisons, pricing, troubleshooting and branded fact checks.
3. Keep brand-free discovery queries separate from branded accuracy checks; include direct competitors and an open-ended set that can reveal unexpected alternatives. Include prompts where no recommendation is legitimate.
4. Freeze prompt IDs, exact text, cohort, and weights. Start with a small stratified pilot; scale only if findings warrant cost. Read [experiment-protocol.md](references/experiment-protocol.md) for the run matrix and scoring.

## 2. Observe real answers

- Test available consumer surfaces (ChatGPT, Claude, Gemini, Perplexity, Google AI search) with fresh sessions; API runs are separate surfaces, not consumer-app proxies. Record actual model/mode if exposed, country/language, search setting, account/personalization state, date and repeated trials. Never infer a location just from a prompt requesting it.
- Preserve raw responses, displayed citations and explicit errors/refusals. Verify cited URLs and classify actual claims, recommendation position, mentions, citations and factual accuracy independently. Note missing or inaccessible platforms rather than simulating them.
- Calculate presence, recommendation rate, citation rate, rank distribution, fixed-cohort share of voice and branded error rate with explicit denominators. Keep non-answer and unavailable counts. Compare equivalent slices; never present a single composite score as causal proof.

## 3. Diagnose the source graph

- Build a source inventory: URLs actually cited, canonical destinations, hosts, authors, dates, claim supported, target/competitor presence and source type. Find frequently cited domains, competitor-only lists, review pages, GitHub/repository docs and videos; examine why the source is useful (evidence, specificity, freshness, clear comparisons), not speculative model internals.
- Cross-check citations against page content. Look for conflicting descriptions, stale price/features, similar-company confusion and unsupported claims; distinguish first-party, independent and syndicated evidence.
- Check public robots directives, sitemap/indexability, CDN/WAF behavior, initial HTML without JavaScript, canonical/status/redirects, broken URLs and verified bot logs. Respect the site's chosen training versus search access policy; a crawlable page is not proof of AI inclusion. Consult current official documentation before editing provider-specific crawler settings.

## 4. Fix the evidence, not the metric

Prioritize gaps by real customer intent, business value, observed errors, effort and confidence. Assign an owner, evidence, expected outcome and acceptance criteria.

- Repair accessible, canonical first-party product/price/feature/docs pages; publish clear limits, update dates, truthful comparisons, use-case answers and original benchmark/research with reproducible methodology. Ensure important facts can be read as visible text, not only in UI widgets or images.
- Correct stale controlled profiles, GitHub READMEs, public docs and changelogs. Suggest factual, transparent correction requests to third-party authors; do not impersonate users or guarantee placement.
- Map useful cited sources that omit the product to legitimate editorial opportunities. Keep source correction/outreach separate from owned-site implementation.
- Measure permitted AI referrals, signups and demos via analytics or CRM, report attribution limits, and prioritize issues actually affecting customers. Read [experiment-protocol.md](references/experiment-protocol.md) for evidence and retest formats.

## 5. Developer-tool lane (when applicable)

Treat agent adoption as an executable onboarding test, not a citation score.

1. Ask supported coding agents neutral product-selection questions; then separately test a named product with only its public installation/docs entry point.
2. In a clean disposable environment, use current supported packages, documented authentication and a minimal real task. Observe installation, configuration, first authenticated call and end-to-end result; capture commands, exit codes, sanitized logs and actual assertions.
3. Compare agent-generated snippets against current SDK/API behavior. Identify deprecated endpoints, incompatible package versions, missing prerequisites, unreadable docs, auth confusion and missing examples. Never rely on generated code without running it.
4. Fix docs/examples and test them from scratch; protect credentials, use sandbox data and budget-limited test accounts. Repeat on relevant agents after releases. Read [agent-onboarding.md](references/agent-onboarding.md).

## 6. Retest and deliver

- Preserve the baseline. Repeat the same prompt matrix with the same surface, settings and denominator where feasible; label changes in models, locale, prompt versions or availability. Report observed deltas and variability, not guaranteed causal effects. Use a separate exploratory panel for newly found questions.
- Deliver a dated audit: scope and missing access, prompt manifest, run evidence, segmented metrics, competitor/source maps, fact-error register, prioritized changes, proof of fixes, before/after results (or explicitly pending), and cost/next-run plan.
- Schedule or run recurring monitoring only with user authorization. Recheck after major releases, pricing changes or material competitor/model changes.

Done means every reported result traces to evidence, unavailable tests remain explicitly unknown, recommended work has acceptance criteria, and any claimed fix is verified. An audit-only task need not publish changes or execute a paid panel.
