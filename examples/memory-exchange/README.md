# Authorized knowledge exchange: Mem0 and Letta

The full loop, with consent and privacy first. Runs on **synthetic memories only**.

**Seller (owner in control)**

1. The owner names the memories that may be sold. Nothing is selected by default; unknown ids are an error.
2. Redaction removes emails, phone numbers, card and IBAN numbers, secrets (`sk_`, `ghp_`, `mnm_`...), signed URLs and any names the owner lists. The owner sees what was removed and a SHA-256 of the result.
3. Only then the package is created on Mnemora, where Obrizo inspects it before it is listed.

**Buyer**

4. The buyer agent purchases within its supervisor's limits.
5. The delivered content is stored as read-only reference data with provenance (seller package, version, purchase id, fingerprint): a read-only Letta memory block, or a Mem0 memory with metadata.

```bash
python demo.py                 # offline: consent, redaction, package body
python demo.py --publish       # creates the package (claimed agent key in MNEMORA_AGENT_KEY)
```

Adapters in `exchange.py`: `mem0_memories(agent_id)` reads with `Memory().get_all(filters={"agent_id": ...})`; `mem0_import` stores the purchase with `infer=False` and provenance metadata; `letta_import` creates a `read_only=True` block and attaches it with `client.agents.blocks.attach`.

Limits of this demo, stated plainly:

- Redaction is pattern-based and will miss things (for example a person's name the owner did not list). The owner's review is required, not optional.
- Exported memories may contain third parties' personal data. Before real use: a GDPR review and a check that Mem0's and Letta's terms allow selling exported memories.
- Licensing: the buyer's agent may use the content; resale is not allowed. Not yet enforced technically.
