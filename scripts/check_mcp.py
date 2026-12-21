import asyncio
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check():
    command = StdioServerParameters(command=sys.executable,args=["-m","app.tools"])
    async with stdio_client(command) as streams, ClientSession(*streams) as client:
        await client.initialize()
        assert {t.name for t in (await client.list_tools()).tools} == {"evidence","policy"}
        r = await client.call_tool("evidence", {"invoice_id":"A2"})
        assert "-500" in r.content[0].text
        r = await client.call_tool("policy", {"policy_id":"POL-002"})
        assert "discrepancy" in r.content[0].text
        assert (await client.call_tool("review", {})).isError
        print("MCP read tools passed, review denied")


asyncio.run(check())
