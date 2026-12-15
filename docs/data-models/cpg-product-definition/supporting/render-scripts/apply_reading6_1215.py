"""Resolves the sixth independent reading (15 December 2026): JSON first, then the document wording.

The quantities of a formulation are stated for an amount of the product, which the formulation version now records.

Usage: python3 apply_reading6_1215.py <package-dir>
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
HERE: Path = Path(__file__).resolve().parent
KEPT: str = "This fact is kept in this one place for"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"expected exactly one match for: {old[:90]!r} (found {text.count(old)})"
    return text.replace(old, new)


drqs: list[dict[str, Any]] = load("data-requirements")
D: dict[str, dict[str, Any]] = {d["id"]: d for d in drqs}
D["DRQ001"]["must_record"].append("The amount of the product that the quantities of a formulation version are stated for")
D["DRQ009"]["must_answer"][1] = "Which nutrients has this product declared for each market?"
D["DRQ024"]["must_answer"] = ["Which of the fourteen United Kingdom allergens does this pack declare?"]
D["DRQ024"]["temporality"] = "as-at"
D["DRQ029"]["temporality"] = "as-at"
D["DRQ029"]["prevent_how"] = ["A product has at most one entry for each allergen in a market at any one time, and each entry has one status."]
save("data-requirements", drqs)

roles: list[dict[str, Any]] = load("roles")
for r in roles:
    if r["id"] == "ROL004":
        r["definition"] = sub(r["definition"], "It holds what its variants share and is never itself made, bought or sold.", "It holds nothing of its own beyond its name and identifiers, and is never itself made, bought or sold.")
save("roles", roles)

sbj: list[dict[str, Any]] = load("subjects")
S: dict[str, dict[str, Any]] = {s["id"]: s for s in sbj}
S["SBJ012"]["definition"] = sub(S["SBJ012"]["definition"], "which of the two tests for a recipe change it met, or whether the recipes differ between markets, and why.",
                                "which of the two tests it met where the change was to a recipe, or whether the recipes differ between markets, and why.")
S["SBJ005"]["definition"] = sub(S["SBJ005"]["definition"], "For an ingredient, the entries state which allergens it carries, using the market list that applies to the product it goes into. The entries are made by the business; the allergens each ingredient carries can be listed from the formulation, so an allergen left off can be seen.",
                                "An ingredient has its own entries, one for each market list it is used under. The business enters them. The design then lists, for any product, the allergens its ingredients carry, so an allergen the product's declaration leaves off can be seen.")
S["SBJ003"]["definition"] = S["SBJ003"]["definition"].rstrip() + " The quantities on every line of a version are stated for the amount of the product that the version records."
save("subjects", sbj)

attrs: list[dict[str, Any]] = load("attributes")
A: dict[str, dict[str, Any]] = {a["id"]: a for a in attrs}
assert "ATR118" not in A
A["ATR001"]["definition"] = f"How much of the ingredient or packaging item is used to make the amount of the product that the formulation version states, in the unit given beside it. {KEPT} a formulation line."
A["ATR100"]["mandatory"] = False
A["ATR101"]["mandatory"] = False
A["ATR100"]["definition"] = A["ATR100"]["definition"].replace("Whether the change altered", "For a change to a recipe, whether the change altered", 1)
A["ATR101"]["definition"] = A["ATR101"]["definition"].replace("Whether the business expected", "For a change to a recipe, whether the business expected", 1)
tmpl: dict[str, Any] = copy.deepcopy(A["ATR027"])
for aid, code, definition, dt, lookup in (
        ("ATR118", "ProductFormulationVersionsBasisAmount", f"The amount of the product that the quantities of this version are stated for, such as 100 or 1. {KEPT} a formulation version.", "FLOAT", None),
        ("ATR119", "ProductFormulationVersionsBasisUnit", f"The unit the basis amount is measured in, such as kilograms or each. {KEPT} a formulation version.", "LOOKUP", "LKP009")):
    a: dict[str, Any] = copy.deepcopy(tmpl)
    a.update({"id": aid, "code": code, "definition": definition, "datatype": dt, "lookup_id": lookup, "mandatory": True, "critical": True, "data_requirement_ids": ["DRQ001"]})
    attrs.append(a)
save("attributes", attrs)

scope: dict[str, Any] = load("scope")
for a_ in scope["assumptions"]:
    if a_["id"] == "SCA008":
        pass
for t in scope["terms"]:
    if t["id"] == "TRM007":
        t["meaning"] = "A product that stands for a group of variants. It holds nothing of its own beyond its name and identifiers, is never made, bought or sold itself, and exists only where there are variants to group."
save("scope", scope)

rp: Path = HERE / "render.py"
r: str = rp.read_text()
r = sub(r, "Each can be checked against the source beside it. Which rules apply to a product depends on the market it is sold in (assumption SCA008).",
        "Most can be checked against the source beside them; REQ053 is the business's own decision and REQ058 is the design's own reading. Which rules apply to a product depends on the market it is sold in (requirement REQ020).")
r = sub(r, "The same product can play several roles at once, so where a definition says a role is separate from another, the two are different things and one product can be both.",
        "The same product can play several roles at once, such as a Made Product that is also an Ingredient. Where a definition says a role is separate from another, the two are different parts, and the same thing does not always play both.")
r = sub(r, "The owner of the matter each concerns is asked to confirm both, in the same way as a requirement.", "The owner named for the most closely related requirement confirms each, in the same way as a requirement.")
r = sub(r, '"both": "Today and as at any past date"', '"both": "As at any date, including today"')
rp.write_text(r)
print("applied: reading 6")

# the United Kingdom allergen question is dated by the same allergen dates (ATR109, ATR110)
_at: list[dict[str, Any]] = load("attributes")
for _x in _at:
    if _x["id"] in ("ATR109", "ATR110") and "DRQ024" not in _x["data_requirement_ids"]:
        _x["data_requirement_ids"].append("DRQ024")
save("attributes", _at)
