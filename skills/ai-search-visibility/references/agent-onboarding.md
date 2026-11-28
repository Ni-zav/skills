# Developer-agent onboarding tests

Use for products with an SDK, API, CLI, plugin or developer integration. These checks extend visibility measurement into working adoption.

## Matrix

Record agent/tool and version, model if known, OS/runtime, package and version, docs URL/commit, test date, network permissions, account scope, environment identifier and task ID. Use independently initialized environments and clear prior conversational context where feasible. Include coding agents actually relevant to customers (e.g. Codex, Claude Code, Cursor); never claim a run on an unavailable tool.

Two distinct lanes:
- Discovery: ask a neutral task requiring the relevant capability; record unsolicited recommendations, source citations, alternatives and rationale.
- Execution: give the official public docs entry point and a concrete task. Avoid hints absent from the docs unless explicitly marked as assisted. Record whether it completes each milestone.

## Acceptance ladder

| Stage | Evidence |
| --- | --- |
| Discover | Actual answer/source supports selection, or explicitly absent |
| Install | Clean environment; real package/CLI resolves and installs |
| Configure | Documented prerequisites and auth work without secret exposure |
| First call | Real sandbox request succeeds with expected status/schema |
| Real task | Meaningful output passes a task-specific assertion |
| Recovery | At least one safe documented error path is handled |
| Repeat | Same procedure works after doc fix or release in a new environment |

Capture sanitized commands, stdout/stderr, exit codes and assertions. Use read-only/sandbox resources and explicit approval for cost or side effects. Do not submit production customer data to agents. Mark mock/fixture and live results separately; generated examples alone are not a pass.

## Common blockers

Wrong package name, deprecated imports, stale sample code, unsupported runtime, missing install step, wrong API base URL, undocumented environment variables, permissions/scopes, auth errors, rate limits and misleading generated snippets. Trace failures to exact docs/code boundaries; repair and run the public quickstart as written. Test the same task again on supported agents and preserve before/after evidence.

## Deliverable

Per-agent pass/fail/blocked results, commands and evidence, time-to-first-success (if observed), doc gaps and owners, reproducible fix, current supported package/endpoint references and regression task. Re-run after significant SDK/API or documentation releases.
