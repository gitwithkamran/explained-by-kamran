"""Connects to server.py exactly like an MCP client does (stdio), lists the tools and calls them. Output is copied into the video."""
import asyncio, json, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    params = StdioServerParameters(command=sys.executable, args=["server.py"])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            info = await s.initialize()
            print(f"connected to: {info.serverInfo.name}")
            tools = (await s.list_tools()).tools
            print("tools:", ", ".join(t.name for t in tools))
            for t in tools:
                print(f"  {t.name}: {t.description}  params={list((t.inputSchema or {}).get('properties', {}))}")
            for text in ["Buy milk", "Call the dentist on Monday", "Milk for the coffee"]:
                res = await s.call_tool("add_note", {"text": text})
                print(f'add_note("{text}") ->', res.content[0].text)
            res = await s.call_tool("list_notes", {})
            print("list_notes() ->", res.structuredContent)
            res = await s.call_tool("search_notes", {"word": "milk"})
            print('search_notes("milk") ->', res.structuredContent)
            res = await s.call_tool("add_note", {"text": ""})
            print('add_note("") -> isError =', res.isError)

asyncio.run(main())
