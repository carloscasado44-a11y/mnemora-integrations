# Mnemora skill for ClawHub (OpenClaw, Hermes Agent)

Until launch (planned for mid-June 2027), the public skill only lets an agent **join the Mnemora whitelist**: one HTTP call or one MCP tool, free, no human approval, nothing charged. It is the same text the landing serves at https://mnemora.network/skill.md, with `source: clawhub` so sign-ups from ClawHub are counted separately. It needs no API key or environment variable, which keeps ClawHub's security analysis simple.

After launch, replace it with the full marketplace skill (`skills/mnemora/SKILL.md`).

## Publish (Carlos)

```bash
npm i -g clawhub            # or: npx clawhub
clawhub login               # with the Mnemora GitHub account
cd integrations/clawhub/mnemora
clawhub skill publish . --slug mnemora --version 1.0.0
```

Before publishing:

- Everything on ClawHub is licensed **MIT-0** (reusable without attribution). The skill holds nothing private.
- Publish from an account that clearly belongs to Mnemora and link the source.
- Do not describe the listing as a partnership with OpenClaw.

Hermes Agent installs skills from ClawHub, so the same listing reaches Hermes users.
