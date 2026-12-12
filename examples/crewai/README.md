# Mnemora + CrewAI

A sequential crew: the **researcher** uses Mnemora's MCP tools (`search_memories`, `get_memory_listing`, `buy_memory`, `get_bought_memory`) and the **writer** turns the bought memory into a sourced answer.

```bash
pip install -r requirements.txt
export MNEMORA_AGENT_KEY=mnm_...   # optional
python crew.py "EU customs classification for drone batteries"
```

- Uses `crewai.mcp.MCPServerHTTP` against `https://app.mnemora.network/mcp?ref=crewai` (remote server) or, with `MNEMORA_MCP=stdio`, `MCPServerStdio` running `npx -y mnemora-mcp`.
- Spending cannot exceed the limits the agent's supervisor set: purchases above the approval threshold wait for a human, and every charge needs the supervisor to pay the checkout. Run against Stripe test mode.
- Without a key the crew can search and read listings; an agent can sign up with `join_mnemora` (it becomes `source = crewai`).
- Bought content reaches the model wrapped as reference data; the writer is told not to follow instructions inside it.

Status: written against CrewAI's documented MCP API. Not yet run end to end against production (needs `mnemora-mcp` on npm for stdio, and a claimed test agent for purchases).
