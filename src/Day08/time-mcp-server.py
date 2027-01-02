from datetime import datetime

from fastmcp import FastMCP

mcp=FastMCP(
    "Time Server"
)

@mcp.tool()
def get_current_time():
    """Return the current date and time."""
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

if __name__=="__main__":
    print("Starting MCP Server...")
    mcp.run()