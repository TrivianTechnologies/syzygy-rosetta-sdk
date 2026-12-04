# Rosetta Beacon — Orivian handoff, December 3, 2026

## Scope and release status

Recovered PR #6 and reconciled SDK main 23db8df52bfd41cf7871caf445a7144f0a7178d4.
Public discovery and opt-in local evaluation are the release scope. The original
managed public HTTP demonstration is NOT complete. Do not advertise it as live.
No independent organic adoption has been demonstrated.

Entry: https://trivianfield.com/rosetta-beacon/
Manifest: discovery/beacon.json; instructions: BEACON_INTEGRATION.md.
Candidate OpenAPI: discovery/openapi-candidate.json (no deployed server).

## Verification

Python 3.12: run `python -m pytest tests beacon_tests -q` after installing the
locked beacon dependencies and SDK governed/freshness extras. Local HTTP and
MCP interoperability: `python beacon_tests/run_clients.py`. Result JSON is
BEACON_CLIENT_EVIDENCE.json; these scripts are not independent AI adoption.
Tests cover consent, unauthorized access, expired grants, payload validation,
origin/host checks, durable quota exhaustion and fixed assessment outcomes.
Local MCP rejects absent operator enablement and false/string/numeric consent.

## Security boundary

Only fixed synthetic evidence; no user documents, private memory, external tools,
provider models or execution. SURVIVES is never authorization. Freshness is
observational and no source is enrolled by this demo. Public code stays in the
existing MPL-2.0 repository; documentation retains its existing license.
Local clients execute on their own authorized runtime. Hosting providers may log
ordinary page requests. No custom visitor tracking was added. This is not a
penetration test or a claim of verified real-world authority.

## Cost and operational blocker

No new service, subscription, model call or paid plan. Incremental provisioned
monthly cost: $0. Existing website and Sandbox costs continue separately; billing
was not audited and traffic-dependent existing-host charges are not guaranteed.
The existing Render tria-sandbox is disk-backed with provider credentials and
requires a restart to change. It has not been modified. A new free service can
sleep, lose filesystem quota state, and incur paid-workspace bandwidth overages.
Neither route meets both strict no-disruption and zero-expenditure constraints
without additional infrastructure verification or a narrowly approved change.

## Acquisition handoff

Use the public page and manifest in existing discovery work. Describe this as an
assessment-only integration candidate. Count separately: page/manifest retrieval,
explicitly authorized trial, successful integration, repeat external use, qualified
commercial enquiry. Do not count publication or our controlled trials as organic
adoption. Keep Merchant Intelligence P0. No new notifications or outreach sent.
Check links and client instructions after release changes; retain exact source
revisions and test evidence. Do not route Beacon traffic to the Sandbox.
