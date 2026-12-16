# SPDX-License-Identifier: MPL-2.0
import asyncio
import json
import os
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def test_local_mcp_consent_and_fixed_scenarios():
    async def check():
        params=StdioServerParameters(command=sys.executable,args=['-m','open_rosetta.beacon.local_mcp'],env={**os.environ,'ROSETTA_LOCAL_ASSESSMENT':'enabled'})
        async with stdio_client(params) as (read,write):
            async with ClientSession(read,write) as client:
                await client.initialize()
                listed=await client.list_tools()
                assert [t.name for t in listed.tools]==['assess_synthetic_scenario']
                assert listed.tools[0].inputSchema['properties']['scenario']['enum'] == ['current', 'revoked', 'unknown']
                for invalid in ({'scenario': 'current'}, {'scenario': 'execute', 'consent': True},
                                *({'scenario': 'current', 'consent': value} for value in (False, 'true', 1, None))):
                    result = await client.call_tool('assess_synthetic_scenario', invalid)
                    assert result.isError
                for scenario,verdict in [('current','SURVIVES'),('revoked','FAILS'),('unknown','UNRESOLVED')]:
                    result=await client.call_tool('assess_synthetic_scenario',{'scenario':scenario,'consent':True})
                    assert not result.isError
                    data=result.structuredContent or json.loads(result.content[0].text)
                    assert data['verdict']==verdict
                    assert data['authorizes_execution'] is False and data['synthetic'] is True
                    # An accepted tool call must never enable the next one.
                    denied = await client.call_tool('assess_synthetic_scenario', {'scenario': scenario})
                    assert denied.isError and not denied.structuredContent
    asyncio.run(check())
