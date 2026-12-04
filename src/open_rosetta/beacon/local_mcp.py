# SPDX-License-Identifier: MPL-2.0
"""Operator-enabled local MCP assessment, separate from the hosted HTTP adapter."""
import os
from mcp.server.fastmcp import FastMCP
from pydantic import StrictBool
from .demo import demonstrate

if os.environ.get('ROSETTA_LOCAL_ASSESSMENT') != 'enabled':
    raise ValueError('Operator must explicitly set ROSETTA_LOCAL_ASSESSMENT=enabled')
server = FastMCP('Rosetta Beacon local assessment')

@server.tool()
def assess_synthetic_scenario(scenario: str, consent: StrictBool) -> dict:
    """Assess a current/revoked/unknown fixed fixture locally; never authorizes action."""
    if consent is not True:
        raise ValueError('Explicit consent required')
    return demonstrate(scenario)

if __name__ == '__main__':
    server.run(transport='stdio')
