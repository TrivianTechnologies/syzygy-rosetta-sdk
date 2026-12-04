# Discover and evaluate Rosetta

Public discovery entry: https://trivianfield.com/rosetta-beacon/
Machine manifest: https://raw.githubusercontent.com/TrivianTechnologies/syzygy-rosetta-sdk/codex/rosetta-beacon/discovery/beacon.json

The public page and manifest describe the actual integration paths. A dedicated
hosted assessment POST endpoint is **not deployed**. Do not send credentials or
POST requests to the conversational sandbox as though it were the beacon.

## Run the existing assessment engine locally

Use an authorized agent runtime with Python 3.11+ and Git. Inspect PR #6 and its
exact commit before installation. Replace COMMIT with that reviewed 40-character
commit hash; a branch name is not an immutable dependency pin.

```sh
python -m pip install 'open-rosetta-sdk @ git+https://github.com/TrivianTechnologies/syzygy-rosetta-sdk.git@COMMIT'
python -m open_rosetta.beacon.local --consent --scenario revoked
```

Expected: `FAILS`, `authorizes_execution: false`, `synthetic: true`. `current`
returns `SURVIVES`; `unknown` returns `UNRESOLVED`. Missing `--consent` fails
without assessment. Unknown scenarios are rejected. These are fixed synthetic
host assertions, not real identity, consent or temporal-validity verification.
No server, model, private memory, payment, secret or external action is involved.
This is executed by the integrating client's authorized machine, never a founder
laptop requirement. Hosted CI and agent runtimes can run it independently.

## MCP stdio

Install the same reviewed source with the `beacon-client` extra. Configure the
client with its own Python executable and operator-authorized environment:

```json
{"mcpServers":{"rosetta-beacon-local":{"command":"python","args":["-m","open_rosetta.beacon.local_mcp"],"env":{"ROSETTA_LOCAL_ASSESSMENT":"enabled"}}}}
```

Discover with `tools/list`; invoke `assess_synthetic_scenario` with
`{"scenario":"unknown","consent":true}`. Explicit operator enablement and
per-call consent are separate checks. The local adapter has no network transport,
no fallback into hosted execution and no credential requirement. It deliberately
has a distinct module from `open_rosetta.beacon.mcp`, the credentialed HTTP client.

## Current architecture

Rosetta SDK main `23db8df52bfd41cf7871caf445a7144f0a7178d4` adds optional
freshness observations. This candidate reconciles that main without changing
assessment semantics, established dependency pins or the shared verifier.
Freshness is an independent observation, not permission. The beacon has no enrolled
authoritative source and makes **no verified freshness claim**. TRIA retains its
separate consent/permission/final-handoff role. Private Syzygy Core is neither
published nor a dependency of these public paths.

## Public HTTP candidate

`discovery/openapi-candidate.json` documents the implemented but unhosted HTTP
service. Its `servers` list is empty and it is explicitly labeled undeployed.
For authorized self-hosting, use deploy/beacon/README.md, an exact HTTPS origin,
scoped expiring bearer grants, persistent quota storage, TLS, bounded ingress and
privacy-preserving host logs. Local assessment never becomes an execution ticket.

## Operational distinction

Discovery and local adoption can proceed now. A managed public HTTP demonstration
still requires a deployment decision that satisfies zero additional expenditure
and no sandbox disruption. The existing Render service has a disk and provider
credentials; changing it can restart active conversations. A separate free Render
service sleeps, loses local quota state and can accrue bandwidth charges in a paid
workspace. Neither has been silently substituted for the approved constraints.
