from mcp.server.fastmcp import FastMCP
import sqlite3

# ponytail: FastMCP reduces boilerplate. We expose DB functions as standard MCP tools.
mcp = FastMCP("ERP_Supply_Chain")

DB_PATH = "erp_database.sqlite"

@mcp.tool()
def get_inventory() -> str:
    """Returns the current inventory levels and minimum thresholds."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT item_id, name, quantity, min_threshold, supplier_id FROM inventory")
    rows = c.fetchall()
    conn.close()
    
    result = "Inventory Data:\n"
    for r in rows:
        result += f"- {r[0]} ({r[1]}): Qty {r[2]} (Min: {r[3]}) [Supplier: {r[4]}]\n"
    return result

@mcp.tool()
def get_supplier_info(supplier_id: str) -> str:
    """Returns detailed information about a specific supplier by ID."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT name, location, lead_time_days, status FROM suppliers WHERE supplier_id=?", (supplier_id,))
    row = c.fetchone()
    conn.close()
    
    if row:
        return f"Supplier: {row[0]}\nLocation: {row[1]}\nLead Time: {row[2]} days\nStatus: {row[3]}"
    return "Supplier not found."

@mcp.tool()
def draft_purchase_order(item_id: str, supplier_id: str, quantity: int) -> str:
    """Drafts a purchase order for manager approval (Human-in-the-loop Security feature)."""
    # ponytail: SDD pattern. Agent shouldn't execute purchases directly.
    return f"PO_DRAFT_CREATED: Order {quantity}x of {item_id} from {supplier_id}. Awaiting Manager Approval."

if __name__ == "__main__":
    mcp.run(transport='stdio')
