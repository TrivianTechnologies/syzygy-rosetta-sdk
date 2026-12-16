# Rosetta Beacon

[Public discovery](https://trivianfield.com/rosetta-beacon/) · [Current manifest](https://raw.githubusercontent.com/TrivianTechnologies/syzygy-rosetta-sdk/main/discovery/beacon.json)

Rosetta Beacon is Trivian Technologies’ public discovery entry for the Syzygy Rosetta SDK. Reading the page or JSON requires no account. A local CLI and a local MCP stdio tool demonstrate one SDK assessment profile. The broader SDK and the separate [TRIA governance kernel](https://github.com/TrivianTechnologies/tria-sdk) have their own APIs. This demo never invokes TRIA or private Syzygy Core.

## Review before running

Use only a machine and runtime whose operator approved installation and assessment. A trusted host should allow only reviewed commands and control installation, process launch, tool availability and any per-call approvals. A switch or terminal prompt the agent can supply offers no assurance of human approval.

Reviewed runtime `2206535cb5c19fbc622888474bd3da9fa74002fc` from [TrivianTechnologies/syzygy-rosetta-sdk](https://github.com/TrivianTechnologies/syzygy-rosetta-sdk/commit/2206535cb5c19fbc622888474bd3da9fa74002fc). GitHub organization ID `336547142` and repository ID `1258881706` identify this source. Confirm the source out of band before trusting a new pin. [PR #6](https://github.com/TrivianTechnologies/syzygy-rosetta-sdk/pull/6) merged the original Beacon. The SDK package is still a development build.

## Local CLI

Use Git and Python 3.11+ with venv and pip. The following POSIX replay uses CPython 3.12 on Linux x86_64 with glibc 2.34+ and a new working directory. First fetch and inspect the exact source, build configuration and dependency lock. Getting code and dependencies normally requires network access.

```sh
git clone --no-checkout https://github.com/TrivianTechnologies/syzygy-rosetta-sdk.git beacon-source
cd beacon-source
git checkout --detach 2206535cb5c19fbc622888474bd3da9fa74002fc
test "$(git rev-parse HEAD)" = 2206535cb5c19fbc622888474bd3da9fa74002fc || exit 1
```

After review and host approval, use the hash-checked wheel set for the complete demo and test environment. On an offline machine with those wheels already staged, add `--no-index --find-links /path/to/wheels` to the first pip command.

```sh
set -eu
python3.12 -m venv ../beacon-env
PY="$PWD/../beacon-env/bin/python"
"$PY" -m pip install --require-hashes --only-binary=:all: -r deploy/beacon/linux-py312.lock
"$PY" -m pip install --no-index --no-deps --no-build-isolation .
"$PY" -m pip check
"$PY" -I -m open_rosetta.beacon.local --consent --scenario revoked
```

Expect `FAILS`, `authorizes_execution: false` and `synthetic: true` with diagnostics. For the CLI alone in a new environment, `python -m pip install --no-deps .` from the same reviewed checkout installs the package with no runtime dependencies. Build tools may be fetched. For a portable MCP installation, use `python -m pip install '.[beacon-client]'` there. These shorter installs do not reproduce the full locked environment.

## MCP stdio

Use a clean working directory without a `.env` file, minimal environment and no credentials. Replace the executable below with the absolute path printed by `echo "$PY"`. Disable automatic approvals unless the operator explicitly allows this exact test.

```json
{
  "mcpServers": {
    "rosetta-beacon-local": {
      "command": "/absolute/path/to/beacon-env/bin/python",
      "args": ["-I", "-m", "open_rosetta.beacon.local_mcp"],
      "env": {"ROSETTA_LOCAL_ASSESSMENT": "enabled"}
    }
  }
}
```

Initialize the client and use `tools/list`. Expect only `assess_synthetic_scenario`. Call it with `{"scenario":"unknown","consent":true}`. Expect `UNRESOLVED`. A second call without `consent` must return an error. Send only these two fields. The separately configured `open_rosetta.beacon.mcp` is a networked adapter for a self-hosted HTTP service. Do not launch it for this demo.

## What a result means

<!-- claim:C1 -->
Every successful assessment returns `authorizes_execution: false`. Even `SURVIVES` grants no permission to act. The demo never executes an action or issues an execution ticket.

<!-- claim:C2 -->
The three fixed synthetic scenarios return `synthetic: true`. `current` returns `SURVIVES`, `revoked` returns `FAILS` and `unknown` returns `UNRESOLVED`. They verify no real identity, consent, authority or freshness. Errors yield no assessment.

A successful result describes the SDK’s evaluation of supplied assertions. The processing acknowledgement does not determine the fixture’s `consent_current` value. A denied call, invalid scenario or startup error may lack both result fields. Treat errors and missing fields as a stop condition.

## Input checks and human approval

<!-- claim:C3 -->
An agent can supply both acknowledgements. The CLI requires `--consent` (`cli_consent_flag`). Every MCP call needs the JSON boolean `consent: true` (`mcp_consent_argument`). Neither check identifies the caller.

<!-- claim:C4 -->
MCP also requires `ROSETTA_LOCAL_ASSESSMENT=enabled` (`mcp_enablement_env`) at startup. Any other value or a missing setting stops startup before tool discovery. An agent can set it if the runtime allows. Both MCP checks are required. Enablement grants no authority.

The CLI exits 2 before assessment when the flag is omitted. Use its full spelling. A missing, false, null, string or numeric MCP acknowledgement fails, even after a successful call. The enablement setting is evaluated when the module loads. Restart the process to change its launch configuration.

<!-- claim:C5 -->
These checks establish neither human identity nor consent provenance, informed human consent or a human-controlled trust boundary.

<!-- claim:C6 -->
Beacon neither enforces nor attests human approval. The integrating runtime must enforce any required approval outside the agent’s control. Stop if that approval cannot be verified.

Host administrators must keep configuration and policy outside the agent’s write access. Anyone able to run arbitrary Python can call the fixture directly. The demo provides no real-world grant or consent record.

## Evidence and privacy

<!-- claim:C7 -->
As of 2026-12-16, commissioned testing and controlled discovery are documented. Two separately configured agent clients started at the supplied page and ran earlier code. Independent third-party execution and organic adoption remain unknown.

[Historical CLI trial](https://github.com/TrivianTechnologies/syzygy-rosetta-sdk/blob/a69870204c4c4fb6f3f5194d15780d04232fcf73/docs/BEACON_AGENT_CLI.json) · [Historical MCP trial](https://github.com/TrivianTechnologies/syzygy-rosetta-sdk/blob/a69870204c4c4fb6f3f5194d15780d04232fcf73/docs/BEACON_AGENT_MCP.json) · [Current replay](BEACON_REPLAY.json) · [Security and reproduction](../SECURITY.md)

The installed demo ran offline. A separate CPython audit observed no internet socket events during tested calls. Native code and startup before instrumentation fall outside that check. CLI arguments and MCP messages carry the acknowledgement. Clients, logs, error messages and command history can retain it. Supply no private data.

## Deployment status

<!-- claim:C8 -->
There is no hosted assessment endpoint or remote MCP server. Never send Beacon requests or credentials to the TRIA Conversational Sandbox.

[OpenAPI candidate](../discovery/openapi-candidate.json) describes the unhosted HTTP implementation. The reserved `.invalid` server is a placeholder. Do not invoke it. [Self-hosting](../deploy/beacon/README.md) requires a separately approved origin, scoped expiring grants, a durable quota ledger and bounded ingress. No public credential is offered.

## Compatibility

Discovery version 1.1.0 retains the `rosetta-beacon-discovery/1` family and the original field types. Ignore unfamiliar additive keys or update closed validators using [the schema](../discovery/schema.json). The legacy `requires_operator_authorization` field expresses a host obligation. `requires_consent` denotes an input requirement. Neither attests approval. Use the manifest’s runtime pin for installation and its separate immutable artifact links for documentation and evidence. Historical trials retain their own tested revisions. Replace abbreviated CLI flags and any coerced HTTP-adapter booleans with the documented inputs.
