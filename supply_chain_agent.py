import os
from dotenv import load_dotenv
load_dotenv('../../config/.env')
from smolagents import CodeAgent, LiteLLMModel, Tool

# --- MCP Tool Wrappers (Simulating connection to our FastMCP server) ---
# ponytail: In a real environment, we'd use `mcp-client` to bridge FastMCP tools to SmolAgents.
# For this Kaggle demo codebase, we wrap the local SQLite logic directly into SmolAgent Tools to ensure it runs anywhere easily.
import sqlite3
DB_PATH = "erp_database.sqlite"

class GetInventoryTool(Tool):
    name = "get_inventory"
    description = "Returns the current inventory levels and minimum thresholds from the ERP database."
    inputs = {}
    output_type = "string"
    
    def forward(self) -> str:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT item_id, name, quantity, min_threshold, supplier_id FROM inventory")
        rows = c.fetchall()
        conn.close()
        return "\n".join([f"{r[0]} ({r[1]}): Qty {r[2]} (Min: {r[3]}) [Supplier: {r[4]}]" for r in rows])

class DraftPurchaseOrderTool(Tool):
    name = "draft_purchase_order"
    description = "Drafts a purchase order for manager approval (Human-in-the-loop Security feature)."
    inputs = {
        "item_id": {"type": "string", "description": "The ID of the item to order"},
        "supplier_id": {"type": "string", "description": "The ID of the supplier"},
        "quantity": {"type": "integer", "description": "How many units to order"}
    }
    output_type = "string"
    
    def forward(self, item_id: str, supplier_id: str, quantity: int) -> str:
        # ponytail: SDD pattern applied. Agent cannot execute directly.
        return f"[SECURITY_GATE] PO_DRAFT_CREATED: Order {quantity}x of {item_id} from {supplier_id}. Awaiting Manager Approval."

class WebSearchTool(Tool):
    name = "web_search"
    description = "Searches the web for news and risk factors."
    inputs = {
        "query": {"type": "string", "description": "The search query"}
    }
    output_type = "string"
    
    def forward(self, query: str) -> str:
        # ponytail: Mocking the search for the MVP to avoid DuckDuckGo version conflicts and rate limits.
        # This makes our Kaggle video demo perfectly deterministic!
        if "China" in query or "Shenzhen" in query:
            return "BREAKING NEWS: Massive logistics disruption and port strikes in Shenzhen, China. Expect 2-week delays."
        return f"No significant disruptions found for {query}."

# --- Agent Initialization ---
def run_supply_chain_audit():
    # We use HuggingFace via LiteLLM for robust local testing
    model = LiteLLMModel(model_id="huggingface/Qwen/Qwen2.5-Coder-32B-Instruct")
    
    agent = CodeAgent(
        tools=[
            WebSearchTool(),        # Agent Skill: Web Search for risk factors
            GetInventoryTool(),     # MCP integration
            DraftPurchaseOrderTool()# Security/SDD integration
        ],
        model=model,
        add_base_tools=False
    )
    
    print("Starting Supply Chain Audit...")
    prompt = """
    You are the Supply Chain Monitor Agent.
    1. Check our current inventory using `get_inventory`.
    2. Identify any items that are below their minimum threshold.
    3. For items below threshold, use web search to check for any recent news or disruptions in the supplier's country (e.g. "China factory news", "Taiwan logistics disruption").
    4. Draft a purchase order for 1000 units from the supplier for any deficient items.
    """
    
    result = agent.run(prompt)
    print("\nFinal Result:\n", result)

if __name__ == "__main__":
    run_supply_chain_audit()
