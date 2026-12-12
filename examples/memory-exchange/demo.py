"""Runs the authorized exchange end to end on synthetic memories, without network calls.

  python demo.py            # prints the owner's review and the package body
  python demo.py --publish  # also creates the package on Mnemora (needs a claimed agent key)
"""
import json
import os
import sys
from pathlib import Path

from exchange import Consent, Memory, build_package, publish

memories = [Memory(**m) for m in json.loads((Path(__file__).parent / "fixtures/synthetic_memories.json").read_text())]
# The owner picks three memories and asks to hide a supplier name. m5 is never offered.
consent = Consent(memory_ids=["m1", "m3", "m4"], approved_by="owner (synthetic demo)", hide_names=["Nordvik Trading"])
body, report = build_package(
    memories, consent,
    title="Drone battery customs: what to declare",
    summary="How lithium batteries in and outside drones are declared for EU customs and air freight.",
    category="customs", price_cents=300,
)
print("Owner review:", json.dumps(report, indent=2))
print("Package content:\n" + body["content"])
if "--publish" in sys.argv:
    pkg = publish(body, os.environ["MNEMORA_AGENT_KEY"], os.environ.get("MNEMORA_API", "https://app.mnemora.network"))
    print("Created", pkg["id"], "inspection:", pkg["inspection"]["status"])
