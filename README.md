# Supply Chain Monitor 📦🤖

A multi-agent supply chain monitoring system built for the **Kaggle 5-Day AI Agents: Intensive Vibe Coding Course With Google**.

## 🚀 Key Concepts Demonstrated
1. **MCP (Model Context Protocol):** Securely reads from an enterprise ERP database (SQLite) without exposing raw data to the LLM.
2. **Agent Skills (Dynamic Context):** Integrates live web search to identify geopolitical or weather risks in supplier regions.
3. **Security & SDD (Spec-Driven Development):** Enforces a "Human-in-the-loop" constraint. The agent can only draft purchase orders, never execute them directly.

## 🛠 Setup & Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your Google AI Studio API key:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
3. Generate the mock ERP database:
   ```bash
   python generate_mock_db.py
   ```
4. Run the Agent:
   ```bash
   python supply_chain_agent.py
   ```

## 🎥 Video Demonstration
*(Link to YouTube/Loom video here)*

## 📝 Kaggle Writeup Link
*(Link to Kaggle discussion post here)*
