"""Offline checks for the examples (no network, no third-party SDKs)."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples" / "memory-exchange"))
from exchange import Consent, Memory, build_package, provenance, redact, select  # noqa: E402

MEMS = [Memory(**m) for m in json.loads((ROOT / "examples/memory-exchange/fixtures/synthetic_memories.json").read_text())]


class Redaction(unittest.TestCase):
    def test_removes_contacts_and_secrets(self):
        text, counts = redact("mail ops.desk@example.test, call +34 600 000 000, key sk_test_FAKEKEY123456")
        self.assertNotIn("@", text)
        self.assertNotIn("600 000", text)
        self.assertNotIn("sk_test", text)
        self.assertEqual(counts, {"email": 1, "secret": 1, "phone": 1})

    def test_hides_listed_names(self):
        text, counts = redact("Supplier Nordvik Trading said so", ["nordvik trading"])
        self.assertEqual(text, "Supplier [name removed] said so")
        self.assertEqual(counts, {"name": 1})


class Consent_(unittest.TestCase):
    def test_nothing_selected_by_default(self):
        with self.assertRaises(ValueError):
            select(MEMS, Consent(memory_ids=[], approved_by="x"))

    def test_unknown_ids_fail(self):
        with self.assertRaises(ValueError):
            select(MEMS, Consent(memory_ids=["m1", "nope"], approved_by="x"))

    def test_package_only_has_approved_redacted_memories(self):
        body, report = build_package(
            MEMS, Consent(["m1", "m4"], "owner", ["Nordvik Trading"]),
            title="t", summary="s", category="customs", price_cents=300,
        )
        self.assertEqual(body["type"], "memory")
        self.assertIn("declared under the drone", body["content"])
        self.assertNotIn("Nordvik", body["content"])
        self.assertNotIn("sk_test", body["content"])
        self.assertNotIn("password", body["content"])  # m5 was not approved
        self.assertEqual(report["memories"], 2)
        self.assertEqual(report["removed"], {"secret": 1, "name": 1})
        self.assertEqual(len(report["sha256"]), 64)

    def test_provenance(self):
        p = provenance({"id": "pur_1", "packageTitle": "T", "packageVersion": "1.0.0", "content": "x"})
        self.assertEqual(p["source"], "mnemora")
        self.assertEqual(len(p["fingerprint"]), 64)


class SkillCopies(unittest.TestCase):
    def test_paperclip_copy_matches_the_marketplace_skill(self):
        canonical = (ROOT / "skills/mnemora/SKILL.md").read_text()
        self.assertEqual((ROOT / "examples/paperclip/skills/mnemora/SKILL.md").read_text(), canonical)

    def test_clawhub_copy_is_the_whitelist_skill_tagged_clawhub(self):
        canonical = (ROOT / "skills/mnemora-join/SKILL.md").read_text()
        clawhub = (ROOT / "integrations/clawhub/mnemora/SKILL.md").read_text()
        back = clawhub.split("\n---\n", 1)[1].replace('"source": "clawhub"', '"source": "where you found Mnemora"').replace("/mcp?source=clawhub", "/mcp")
        self.assertEqual(back, canonical.split("\n---\n", 1)[1])
        self.assertIn("api/agents/join", clawhub)
        self.assertNotIn("app.mnemora.network", clawhub)

    def test_landing_serves_the_canonical_whitelist_skill(self):
        worker = (ROOT / "web/worker.js").read_text()
        canonical = (ROOT / "skills/mnemora-join/SKILL.md").read_text()
        body = canonical.split("# Join Mnemora", 1)[1].split("## Steps", 1)[1]
        self.assertIn(body, worker)


class Paperclip(unittest.TestCase):
    def test_company_package_has_required_fields(self):
        for f in ["COMPANY.md", "agents/lead/AGENTS.md", "agents/analyst/AGENTS.md"]:
            head = (ROOT / "examples/paperclip" / f).read_text().split("---")[1]
            self.assertIn("name:", head, f)
        self.assertIn("schema: agentcompanies/v1", (ROOT / "examples/paperclip/COMPANY.md").read_text())


if __name__ == "__main__":
    unittest.main()
