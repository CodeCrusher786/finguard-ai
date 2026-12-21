"""Local read-only MCP access to the synthetic fixture and policy library."""
from mcp.server.fastmcp import FastMCP
from .engine import DATA, reconcile
from .agent import DOCS

server = FastMCP("FinGuard lab")
records = {row["invoice_id"]:row for row in reconcile(
    *( (DATA/"fixtures"/(name+".csv")).read_text() for name in ("orders","settlements") ))}


@server.tool()
def evidence(invoice_id: str) -> dict:
    """Read a synthetic invoice by its exact fixture ID."""
    return records.get(invoice_id, {"error":"Unknown synthetic invoice"})


@server.tool()
def policy(policy_id: str) -> str:
    """Read one policy from the bundled library."""
    return DOCS.get(policy_id, "Unknown policy")


if __name__ == "__main__":
    server.run(transport="stdio")
