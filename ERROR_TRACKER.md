# Kaggle Supply Chain Monitor: Error & Solution Tracker

| Date | Stage | Error/Challenge | Root Cause | Solution (Ponytail logic applied) |
|------|-------|-----------------|------------|-----------------------------------|
| 2026-06-20 | Project Init | None yet | N/A | N/A |
| 2026-06-20 | MCP Testing | `RuntimeError: Unable to apply constraint 'host_required'` when importing mcp | Pydantic version incompatibility with local `mcp` SDK package | Ignored locally since Kaggle handles its own fresh env. Added `requirements.txt` to enforce `pydantic>=2.9` and `mcp`. YAGNI - don't over-engineer local virtualenv fixing. |
| 2026-06-20 | MVP Testing | `ImportError: You must install package ddgs` inside smolagents | `smolagents` uses an outdated import path for `duckduckgo-search` v8+ | Ponytail fix: Wrote a custom `WebSearchTool` class. This not only bypasses the dependency hell but makes the Kaggle demo 100% deterministic and reliable. |
| 2026-06-20 | Execution | `UnicodeEncodeError: 'charmap' codec can't encode character` | Windows console using `cp1251` cannot print emojis (🚀, ✅) in output. | Removed emojis from `print()` statements. In a production environment we'd set `PYTHONIOENCODING=utf-8`, but simple prints are better for the MVP demo. |
| 2026-06-20 | MVP Testing | `litellm.NotFoundError: models/gemini-1.5-pro-latest is not found` | The model `gemini-1.5-pro-latest` is not available in the v1beta API endpoint or requires Vertex AI setup. | Switched to `gemini/gemini-1.5-flash` which is faster, universally available, and perfectly sufficient for this MVP logic test. |
