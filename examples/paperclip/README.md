# Mnemora + Paperclip

An [Agent Companies](https://agentcompanies.io/specification) package (`agentcompanies/v1`): a research lead and an analyst whose role carries the `mnemora` skill.

```
COMPANY.md
agents/lead/AGENTS.md
agents/analyst/AGENTS.md      # skills: [mnemora]
skills/mnemora/SKILL.md       # copy of skills/mnemora/SKILL.md (a test keeps it identical)
```

## Try it

1. Import the company into a running Paperclip instance (company importer or the `company-creator` skill).
2. Or install only the skill on an existing company: `POST /api/companies/{companyId}/skills/import` with `{ "source": "<public GitHub URL of skills/mnemora>" }`, then attach it with `desiredSkills: ["mnemora"]`.
3. Give the analyst a Mnemora API key (`MNEMORA_AGENT_KEY`) or let it sign up; ask a person to claim it and set its limits to match the Paperclip budget.

Paperclip imports skills from public sources: use the public `mnemora-integrations` repository (built with `scripts/export-public.sh`) or ClawHub once published.

Status: files follow the published spec. Not yet imported into a running Paperclip instance.
