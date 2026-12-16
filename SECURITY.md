# Rosetta Beacon security and verification

## Trust boundary

Reading the manifest is public. Only a trusted host can approve installation and use. Check the repository identity and full commit through a trusted channel before installing. Hashes detect changed bytes against a trusted reference. They cannot authenticate a reference delivered by an untrusted source.

Use a clean, dedicated working directory and environment with no secrets, an absolute interpreter path, restricted filesystem access, denied egress and host resource limits. Approve only reviewed commands and tools through policy the agent cannot edit. If a person must approve, require a decision tied to the actual operation in a separate trusted interface. Deny on missing, stale, mismatched or unverifiable approval. A writable config file, shell confirmation, agent-set variable or call argument cannot substitute for that policy.

`local.py` checks a flag. `local_mcp.py` checks a launch setting and a per-call boolean. Neither authenticates the supplier. Someone with arbitrary Python access can invoke `demo.demonstrate` directly. There are no local execution privileges or real-world grants to obtain from a verdict. Do not use this code to authorize real actions. A host can consume resources by launching processes repeatedly. Local quota enforcement belongs to the host.

## Data and transport

The CLI and stdio server use fixed scenario names and the SDK assessment engine. The local handlers contain no model call, secret requirement, assessment store or telemetry sink. Avoid sensitive inputs. Process arguments, validation errors, command history, MCP transcripts and surrounding hosts may record inputs. The MCP dependency can read `.env` in its working directory. Use an empty directory. The distribution includes a separate HTTP adapter, and installing the client extra installs network-capable libraries. Discovery and package retrieval may also be logged.

The optional HTTP candidate is unhosted. Its bearer grants are scoped and expiring. Possession cannot establish human identity. The host uses a durable ledger with per-grant counters keyed by token digest, global counters and verdict totals. It limits requests to 10 per grant per minute and 120 globally per minute, with a 10,000-assessment cap per ledger. These controls can deny legitimate traffic and cannot guarantee infrastructure cost or uptime. The public OpenAPI artifact uses a reserved `.invalid` placeholder. An empty server list would default to `/` under [OpenAPI 3.1 section 4.8.1](https://spec.openapis.org/oas/v3.1.0.html#openapi-object). Never submit credentials to the placeholder, landing page or sandbox.

## Replay

Use a full Git clone of the release, including parents. The [integration guide](docs/BEACON_INTEGRATION.md) covers installing the reviewed runtime. For a release audit run the following from the release checkout with the same clean Linux CPython 3.12 environment. Keep the reviewed runtime installed. The repository checks require Git history.

```sh
python -m pip check
python beacon_tests/check_release.py
python -m pytest -q beacon_tests
unshare -Urn python -m pytest -q beacon_tests/test_local.py beacon_tests/test_local_mcp.py
unshare -Urn python -I beacon_tests/check_local_network.py
python beacon_tests/run_clients.py
```

The release gate reads local Git objects, checks content hashes, schema, evidence, guide and directory **source**. It never contacts the directory. To verify publication separately, retrieve the live page and directory and compare their visible revision, warnings, claims and links to the approved source. A blocked fetch or pending refresh is unverified. CI success alone cannot establish publication or enforce branch protection.

Network namespaces require a host that allows unprivileged user namespaces. A failure to create one is an unavailable check. The audit hook starts inside each demo subprocess, excludes local AF_UNIX socket creation and intercepts a deliberate IPv4 socket as a positive control. It cannot cover native code, every dependency path, client actions or activity before hook installation. The final command intentionally exercises a separate loopback server with ephemeral grants. Full SDK regression tests additionally require the repository’s existing `.[governed,freshness]` extras.

## Reporting

Report sensitive concerns privately to the repository maintainers through a verified private channel. Include the affected revision, minimal synthetic reproducer and observed outcome. Keep secrets and personal information out of public issues. Disable the affected host integration pending review. Restore the last trusted runtime and corresponding discovery artifacts together.
