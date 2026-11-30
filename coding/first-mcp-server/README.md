# Build Your First MCP Server (Python)
Video: https://youtu.be/l2Z2Y_wTQTw · Channel: [@ExplainedByKamran](https://www.youtube.com/@ExplainedByKamran)

A tiny "notes" MCP server (`server.py`, about 30 lines) built with the official MCP Python SDK, plus the test client used in the video (`demo_client.py`).

## Run it
```bash
pip install "mcp>=1.20"
python demo_client.py          # starts server.py over stdio, lists the tools and calls them
```
Real output from the video:
```
connected to: my-notes
tools: add_note, list_notes, search_notes
add_note("Buy milk") -> Saved note #1
add_note("Call the dentist on Monday") -> Saved note #2
add_note("Milk for the coffee") -> Saved note #3
list_notes() -> {'result': ['Buy milk', 'Call the dentist on Monday', 'Milk for the coffee']}
search_notes("milk") -> {'result': ['Buy milk', 'Milk for the coffee']}
add_note("") -> isError = True
```

## Use it in Claude Code
```bash
claude mcp add my-notes -- python server.py
```

## What each part does
| Code | Meaning |
|---|---|
| `FastMCP("my-notes")` | create the server |
| `@mcp.tool(...)` | turn a normal function into a tool; type hints become the input schema |
| `Field(min_length=1, max_length=500)` | validate inputs (an empty note is refused) |
| `readOnlyHint=True` | tell clients the tool changes nothing |
| `mcp.run()` | serve over stdio: the client starts this process and talks over stdin/stdout |

Notes are kept in memory: restart the server and they are gone.
Safety: only install MCP servers you trust, and validate every input. `audit.md` is our own heuristic metadata audit of this server (PASS, 2 low notes); it is not a certification.
