# Experiment protocol and evidence model

Prepared 2026-11-28. This is a proposed measurement method, not a claim about any provider's current algorithm or API capabilities.

## Choose a cost-aware run plan

- Pilot: 12–20 representative prompts, one or two accessible surfaces, one or two repetitions, using manual capture if necessary. Include unbranded and branded groups separately.
- Expanded: 50–100+ prompts, more surfaces, languages, countries and repeats where access and budget permit. Calculate calls as the sum of prompt × surface × locale × repeat combinations (avoid double counting locale-specific prompts); estimate token/search and browser/data costs before execution. A few hundred questions are useful only if coverage and cost justify them.
- Fresh consumer sessions with consistent settings where possible; do not use one long conversation for independent trials. Record unobservable settings as unknown. Keep search-enabled and non-search modes separate. Respect terms and rate limits; use permitted APIs and manual UI checks when automated browser access is not authorized.
- For geographic comparisons use legitimate regional access or clearly label language/location as prompt-specified only. Do not circumvent region restrictions.
- A fixed panel supports longitudinal comparison. A separate rotating panel discovers emerging questions and competitors. Record prompt changes as new versions.

## Data contract (CSV or JSONL)

Prompt manifest: prompt_id, version, exact_prompt, intent, branded, persona, budget_band, country, language, use_case, source_type, source_reference, cohort_weight.

Runs: run_id, prompt_id, version, utc_time, provider, surface, model_reported, search_mode, session_state, country_observed, locale, replicate, status (valid/no_answer/error/unavailable), raw_response_path, evidence_path, cost, notes.

Answer coding: run_id, entity_id, exact_mention, recommended, rank_if_ordered, sentiment_or_qualification, claim_id, cited_url, supported_claim, reviewer, ambiguity_notes. One row per observed entity/claim/citation as needed; deduplicate by run and entity for rates. A neutral mention is not a recommendation. A link to another entity is not a target citation.

Citation inventory: observed_url, canonical_url, domain, source_type, author, date_published_or_updated, claim, verification_status, target_present, competitor_present, observed_count, relevant_prompt_ids.

Fact register: claim_id, expected_fact, authoritative_url, observed_claim, error_type, severity, source_url_if_known, affected_runs, owner, proposed_fix, verification.

Keep immutable raw artifacts or links/screenshots with lawful storage and redaction. Do not expose private customer conversations or secrets. Store dates and version changes; preserve enough context for an independent reviewer to reproduce coding.

## Score only comparable observations

Define N as valid answer runs for the selected prompt cohort, platform, mode, country and time window. Include valid answers with no recommendation. Report attempted/valid/error/unavailable counts separately; missing runs are not zero. Return N/A when denominator is zero.

- Mention rate = valid runs mentioning target / N.
- Recommendation rate = valid runs explicitly recommending target / N.
- Target citation rate = valid runs citing an identifiable target-owned URL / N. Also report independent sources discussing target as a separate metric.
- Position: distribution of explicitly ordered recommendations, plus first-position rate on eligible ordered runs. Do not infer ordering from unordered lists.
- Fixed competitor-cohort recommendation share of voice = target run-entity recommendation count / sum of run-entity recommendation counts across the fixed cohort. Each entity counts once per run. Define the cohort; report open-panel newly observed competitors separately.
- Branded error rate = verifiably incorrect claims / all verifiable assessed claims on branded checks; report unknown/unverifiable claims separately. Also report severity and affected runs.
- Source citation share = deduplicated source-run occurrences / all source-run occurrences in the specified slice.
- AI referrals, signup/demo conversions and conversion rate: define the attribution rule and period; dark/direct traffic is not proof of AI referral.

Example: 20 valid neutral runs, target mentioned in 8, recommended in 3, target cited in 2. Rates are 40%, 15%, 10%; these are not interchangeable. If fixed cohort has 15 recommendation occurrences including target's 3, target share is 20%. Two failed runs are reported separately. Do not mix branded results into these figures.

For repeated trials, report sample sizes and per-prompt variation. Use paired prompt/surface slices for before/after; if quantifying uncertainty, account for repeated observations of the same prompt (e.g. prompt-level bootstrap with enough unique prompts). Small panels are descriptive, not proof of statistically significant movement. If settings or models change, flag comparability limits.

## Report format

1. Scope, budget, sources and exclusions.
2. Metrics by surface, locale, intent and time; competitor table; missing data.
3. Citation/source graph and fact-error register with actual snippets and URLs.
4. Remediation backlog: impact, evidence IDs, proposed fix, owner, effort, confidence, acceptance test.
5. Retest: baseline/candidate run IDs, observed delta, sample sizes and confounders.
6. Monitoring plan (if authorized): stable panel, cadence, spend ceiling, reporting location.

## Tooling menu (not requirements)

Manual browser and CSV/SQLite are sufficient for a baseline. At scale, consider official AI APIs, authorized regional/browser access, SERP providers (e.g. DataForSEO or SerpAPI), crawl tooling (e.g. Screaming Frog), backlink/research tools (e.g. Ahrefs or Semrush), GA4/PostHog, Search Console and Bing Webmaster Tools, plus a durable evidence store. Validate availability, pricing, access and terms at execution time. No tool alone supplies all consumer-answer evidence. Never treat API results as verified consumer UI results.
