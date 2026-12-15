"""How the United States rule for sugars put in is handled (15 December 2026): source -> requirement -> data requirement -> model.

Usage: python3 apply_sugars_1215.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


reqs: list[dict[str, Any]] = load("requirements")
assert not any(r["id"] == "REQ057" for r in reqs)
reqs.append({
    "id": "REQ057", "category": "Declaration", "owner": "Regulatory lead", "subgroup_id": None, "satisfied_by": "model", "status": "active", "withdrawn_reason": None,
    "statement": ("In the United States the sugars a food declares as put in are those put in during processing or packaged as such, such as sugar, syrups, honey and juice concentrated beyond its own sugar. "
                  "Sugars that are naturally in the food, such as milk sugar, are counted in the total sugars only. Some juice concentrate is left out, according to how the finished product uses it. "
                  "Where a food holds both natural and put-in sugars, the manufacturer keeps records to verify the amount declared."),
    "source_ids": ["SRC070"]})
save("requirements", reqs)

drqs: list[dict[str, Any]] = load("data-requirements")
d9: dict[str, Any] = next(d for d in drqs if d["id"] == "DRQ009")
d9["business_requirement_ids"] = d9["business_requirement_ids"] + ["REQ057"]
d9["must_record"] = d9["must_record"] + ["For a United States declaration, how much of the sugars were put in, for each product and ingredient"]
d9["must_answer"] = d9["must_answer"] + ["How much of this product's sugars were put in, and which ingredients bring them?"]
save("data-requirements", drqs)

lks: list[dict[str, Any]] = load("lookups")
l3: dict[str, Any] = next(l for l in lks if l["id"] == "LKP003")
for v in l3["values"]:
    if v["code"] == "ADDEDSUGARS":
        v["definition"] = ("The sugars put into the food during making, or packaged as such, within the total sugars, which the United States requires. "
                           "Sugars naturally in the food, such as milk sugar, are not part of it.")
save("lookups", lks)

scope: dict[str, Any] = load("scope")
n: int = max(int(a["id"][3:]) for a in scope["assumptions"]) + 1
scope["assumptions"].append({"id": f"SCA{n:03d}", "statement": "Whether the sugars an ingredient brings count as put in, for a given finished product, is judged by the person responsible from the United States rule. The design holds the declared value and how it was arrived at, and does not work it out."})
save("scope", scope)

state: dict[str, Any] = load("state")
m: int = max(int(s["id"][3:]) for s in state["scenarios"]) + 1
state["scenarios"].append({"id": f"SCN{m:03d}", "question": "How much of this product's sugars were put in, and which ingredients bring them?", "data_requirement_ids": ["DRQ009"], "kind": "designed",
                           "as_at": "as-at", "path": ["REL001", "SBJ006", "ATR037", "ATR038", "ATR103", "ATR104", "ATR039"], "result": "pass", "reason": ""})
save("state", state)
print(f"applied: REQ057, SCA{n:03d}, SCN{m:03d}")
