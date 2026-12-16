# Rosetta Beacon

Trivian Technologies’ discovery page for the Syzygy Rosetta SDK. Try three fixed assessments locally with Python or MCP stdio.

## Start here

Read the [discovery manifest](https://raw.githubusercontent.com/TrivianTechnologies/syzygy-rosetta-sdk/main/discovery/beacon.json) and follow its pinned integration guide. Inspect the [reviewed runtime](https://github.com/TrivianTechnologies/syzygy-rosetta-sdk/commit/2206535cb5c19fbc622888474bd3da9fa74002fc) before installing. The source revision is `2206535cb5c19fbc622888474bd3da9fa74002fc`. A host operator must approve installation. The separate TRIA SDK handles governance integration.

## What the demo shows

<!-- claim:C1 -->
Every successful assessment returns `authorizes_execution: false`. Even `SURVIVES` grants no permission to act. The demo never executes an action or issues an execution ticket.

<!-- claim:C2 -->
The three fixed synthetic scenarios return `synthetic: true`. `current` returns `SURVIVES`, `revoked` returns `FAILS` and `unknown` returns `UNRESOLVED`. They verify no real identity, consent, authority or freshness. Errors yield no assessment.

## Who controls access

<!-- claim:C3 -->
An agent can supply both acknowledgements. The CLI requires `--consent` (`cli_consent_flag`). Every MCP call needs the JSON boolean `consent: true` (`mcp_consent_argument`). Neither check identifies the caller.

<!-- claim:C4 -->
MCP also requires `ROSETTA_LOCAL_ASSESSMENT=enabled` (`mcp_enablement_env`) at startup. Any other value or a missing setting stops startup before tool discovery. An agent can set it if the runtime allows. Both MCP checks are required. Enablement grants no authority.

<!-- claim:C5 -->
These checks establish neither human identity nor consent provenance, informed human consent or a human-controlled trust boundary.

<!-- claim:C6 -->
Beacon neither enforces nor attests human approval. The integrating runtime must enforce any required approval outside the agent’s control. Stop if that approval cannot be verified.

## Evidence and availability

<!-- claim:C7 -->
As of 2026-12-16, commissioned testing and controlled discovery are documented. Two separately configured agent clients started at the supplied page and ran earlier code. Independent third-party execution and organic adoption remain unknown.

<!-- claim:C8 -->
There is no hosted assessment endpoint or remote MCP server. Never send Beacon requests or credentials to the TRIA Conversational Sandbox.

The installed local demo ran offline in the tested environment. Obtaining packages normally needs network access. Use only synthetic inputs. Clients may retain arguments and logs. The manifest links to the trial records, security notes and undeployed OpenAPI candidate.
