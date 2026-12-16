# SPDX-License-Identifier: MPL-2.0
"""Run the installed CLI and real MCP stdio adapter with a CPython audit hook.

This records Python socket activity after hook installation. Run under a separate
network namespace for offline testing. Native code can bypass a Python hook.
"""
import asyncio
import json
import pathlib
import runpy
import socket
import sys
import tempfile

EXPECTED = {"current": "SURVIVES", "revoked": "FAILS", "unknown": "UNRESOLVED"}


def instrument(log, module, args):
    def observe(event, data):
        if not event.startswith("socket."):
            return
        # asyncio creates a local AF_UNIX socket pair to wake the event loop.
        if event == "socket.__new__" and data[1] == socket.AF_UNIX:
            return
        with open(log, "a", encoding="utf-8") as stream:
            stream.write(event + "\n")
        raise PermissionError("unexpected socket activity")

    sys.addaudithook(observe)
    if module == "positive-control":
        try:
            socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        except PermissionError:
            return
        raise AssertionError("socket control was not intercepted")
    sys.argv = [module, *args]
    try:
        runpy.run_module(module, run_name="__main__")
    finally:
        assert "open_rosetta.beacon.mcp" not in sys.modules
        assert "open_rosetta.beacon.app" not in sys.modules


def check(result, scenario):
    assert result["scenario"] == scenario
    assert result["verdict"] == EXPECTED[scenario]
    assert result["synthetic"] is True
    assert result["authorizes_execution"] is False


async def probe(directory):
    import subprocess
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    def child(log, module):
        return ["-I", str(pathlib.Path(__file__).resolve()), "--child", str(log), module]

    control = directory / "control"
    subprocess.run([sys.executable, *child(control, "positive-control")], check=True)
    assert control.read_text().splitlines() == ["socket.__new__"]
    events = directory / "events"
    events.touch()
    for name in EXPECTED:
        cmd = [sys.executable, *child(events, "open_rosetta.beacon.local"),
               "--scenario", name, "--consent"]
        check(json.loads(subprocess.check_output(cmd, timeout=15)), name)

    denied = subprocess.run([sys.executable, *child(events, "open_rosetta.beacon.local"),
                             "--scenario", "current"], capture_output=True, timeout=15)
    assert denied.returncode == 2 and not denied.stdout
    params = StdioServerParameters(
        command=sys.executable, args=child(events, "open_rosetta.beacon.local_mcp"),
        env={"ROSETTA_LOCAL_ASSESSMENT": "enabled"},
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as client:
            await client.initialize()
            tools = await client.list_tools()
            assert [t.name for t in tools.tools] == ["assess_synthetic_scenario"]
            for name in EXPECTED:
                reply = await client.call_tool(tools.tools[0].name, {"scenario": name, "consent": True})
                assert not reply.isError
                check(reply.structuredContent or json.loads(reply.content[0].text), name)

            denied = await client.call_tool(tools.tools[0].name, {"scenario": "current", "consent": False})
            assert denied.isError
    assert events.read_text() == "", events.read_text()
    print(json.dumps({"cpython": sys.version.split()[0], "socket_control_intercepted": True,
                      "observed_socket_events_excluding_unix_creation": 0,
                      "cli_and_mcp_each": EXPECTED, "authorizes_execution": False}))


if __name__ == "__main__":
    if sys.flags.optimize:
        raise RuntimeError("Run this check with Python assertions enabled")
    if sys.argv[1:2] == ["--child"]:
        instrument(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        with tempfile.TemporaryDirectory() as tmp:
            asyncio.run(asyncio.wait_for(probe(pathlib.Path(tmp)), timeout=60))
