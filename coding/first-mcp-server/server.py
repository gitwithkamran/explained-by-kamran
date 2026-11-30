"""Your first MCP server: a tiny notes app that any MCP client (Claude Desktop, Claude Code, VS Code...) can use.
Video: "Build Your First MCP Server" on @ExplainedByKamran.

Run it (stdio):  python server.py
Requires:        pip install "mcp>=1.20"
"""
from typing import Annotated
from pydantic import Field
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

mcp = FastMCP("my-notes")
NOTES: list[str] = []   # kept in memory: restart the server and the notes are gone


@mcp.tool(annotations=ToolAnnotations(title="Add a note", readOnlyHint=False, destructiveHint=False, idempotentHint=False))
def add_note(text: Annotated[str, Field(description="The note to save", min_length=1, max_length=500)]) -> str:
    """Save a short note."""
    NOTES.append(text.strip())
    return f"Saved note #{len(NOTES)}"


@mcp.tool(annotations=ToolAnnotations(title="List notes", readOnlyHint=True))
def list_notes() -> list[str]:
    """Return every saved note, oldest first."""
    return NOTES


@mcp.tool(annotations=ToolAnnotations(title="Search notes", readOnlyHint=True))
def search_notes(word: Annotated[str, Field(description="Word to look for (case-insensitive)", min_length=1, max_length=50)]) -> list[str]:
    """Return the notes that contain a word."""
    return [n for n in NOTES if word.lower() in n.lower()]


if __name__ == "__main__":
    mcp.run()   # stdio transport: the client starts this process and talks to it over stdin/stdout
