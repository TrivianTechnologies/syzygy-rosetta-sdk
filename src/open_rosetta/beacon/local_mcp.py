# SPDX-License-Identifier: MPL-2.0
"""Local MCP assessment. The host controls access outside this process."""
import os
from typing import Literal
from mcp.server.fastmcp import FastMCP
from pydantic import StrictBool
from .demo import demonstrate

if os.environ.get('ROSETTA_LOCAL_ASSESSMENT') != 'enabled':
    raise ValueError('Local assessment requires ROSETTA_LOCAL_ASSESSMENT explicitly set to enabled')
server = FastMCP('Rosetta Beacon local assessment')

@server.tool()
def assess_synthetic_scenario(
    scenario: Literal['current', 'revoked', 'unknown'], consent: StrictBool,
) -> dict:
    """Assess a fixed fixture locally. Consent acknowledges processing. No verdict grants permission."""
    if consent is not True:
        raise ValueError('Explicit consent required')
    return demonstrate(scenario)

if __name__ == '__main__':
    server.run(transport='stdio')
