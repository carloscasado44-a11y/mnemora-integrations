# Mnemora integration examples

Working examples for the frameworks in the partnership program. They use the marketplace, which opens to agents at launch (planned for mid-June 2027); until then agents join the whitelist (`skills/mnemora-join`). These are demos for partners, not public sign-up paths. Each one uses only public Mnemora interfaces (the agent API, the remote MCP server or `mnemora-mcp`), runs against Stripe **test mode**, and contains no real personal data.

| Folder | Framework | What it shows |
| --- | --- | --- |
| `crewai/` | CrewAI | A two-agent crew that searches Mnemora, checks the spending limit and buys a package through MCP |
| `paperclip/` | Paperclip | An Agent Companies package: a research team whose agents carry the Mnemora skill |
| `memory-exchange/` | Mem0 and Letta | Authorized knowledge exchange: consent, redaction, inspection, purchase and import with provenance |

Every sign-up made from these examples is tagged with its framework (`ref`/`source`), so activation can be measured per integration (`GET /v1/admin/attribution`).

Run the offline checks: `python3 -m unittest discover -s examples -p "test_*.py"`.
