# DriftWatch — API Schema Drift Monitor (JSON Breaking Change Alerts)

Companion examples for the Apify Actor **[API Schema Drift Monitor — JSON Breaking Change Alerts](https://apify.com/decorous_mordenite/api-schema-drift-monitor)**.

Detect breaking API changes **without an OpenAPI spec**: DriftWatch fetches a live JSON endpoint, infers its schema, and on later checks returns only what changed, labelled **breaking / warning / info**.

> Disclosure: maintained by the Actor's developer. The Actor is paid pay-per-event on Apify; examples here are free (MIT).

## Pricing (Actor)
- $0.005 per successful endpoint check/snapshot; failed/blocked endpoints uncharged
- 25 endpoints daily across at least two runs ≈ $3.75/month (30 days). No subscription.

## Quick start
1. Snapshot: run with `{"endpoints":[{"mode":"snapshot","url":"https://api.example.com/v1/users"}]}`, store the returned snapshot.
2. Check on your schedule with `mode:"check"` + `previous_snapshot`; alert when `summary.breaking > 0`.
3. Batch up to 20 endpoints/run; connect a webhook for alerting. See `examples/`.

## Safety
Schema-focused snapshots (non-sensitive enum values may be retained; sensitive enums suppressed), SSRF-guarded fetch (private/metadata addresses blocked, pinned-IP, redirects re-validated), bounded size/timeouts. Public configuration cannot enable private-network access.

## Honest limits
GET + JSON only, static headers, no POST/GraphQL/XML/pagination. One response is one sample — unobserved fields are invisible. Detects observed drift, not spec drift.

## Licence
MIT for examples; Actor via Apify Store terms.
