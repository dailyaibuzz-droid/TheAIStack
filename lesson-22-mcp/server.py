"""A complete MCP server. pip install mcp — then plug into any host."""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("orders")

@mcp.tool()
def refund_status(order_id: str) -> str:
    """Look up the refund status for an order."""
    db = {"A-58291": "refund approved, arrives in 3-5 business days"}
    return db.get(order_id, "order not found")

if __name__ == "__main__":
    mcp.run()          # speaks MCP over stdio — that's it
