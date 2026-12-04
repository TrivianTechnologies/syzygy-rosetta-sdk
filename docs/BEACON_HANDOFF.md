# Rosetta Beacon — Orivian handoff, December 3, 2026

## Scope and release status

Recovered PR #6 and reconciled SDK main 23db8df52bfd41cf7871caf445a7144f0a7178d4.
Public discovery and opt-in local evaluation are the release scope. The original
managed public HTTP demonstration is NOT complete. Do not advertise it as live.
No independent organic adoption has been demonstrated.

Two separately configured AI agent trials started from the public landing page,
followed its links and installed pinned public revision fed9460153b3ccaba5049a3965e935b850eecb62
in isolated environments. CLI and MCP trials both returned the expected three
verdicts and rejected absent/false consent. These are commissioned trials, not
unprompted discovery or external adoption. Raw evidence: [CLI](BEACON_AGENT_CLI.json)
and [MCP](BEACON_AGENT_MCP.json). They validate local integration, not public HTTP hosting.

Public page and manifest returned HTTP 200. The page is included in the existing
WordPress page sitemap and linked from About Trivian. Robots permits crawling;
actual search-engine indexing is unverified.

Entry: https://trivianfield.com/rosetta-beacon/
Manifest: discovery/beacon.json; instructions: BEACON_INTEGRATION.md.
Candidate OpenAPI: discovery/openapi-candidate.json (no deployed server).

## Verification

December verification: **220 tests passed** on Python 3.12; GitHub Actions run
[47249222638](https://github.com/TrivianTechnologies/syzygy-rosetta-sdk/actions/runs/47249222638) succeeded at fed9460153b3ccaba5049a3965e935b850eecb62.
One upstream Starlette/httpx deprecation warning remains.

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

Dependency audit rerun December 3 against deploy/beacon/requirements.lock:
no known vulnerabilities reported. This is a registry advisory check of the
locked Beacon dependencies, not a complete source or supply-chain security audit.
