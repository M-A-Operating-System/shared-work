"""M05: merge four product roles into Ingredient (approved 30 November 2026).

Replaceable Ingredient (ROL005), Permitted Alternative (ROL006), Bought Material (ROL009) and Declared Product (ROL015)
repeat the Ingredient capacity. The arrangement each one stands for is carried by the verb of its relationship.

Usage: python3 apply_m05_1130.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG = Path(sys.argv[1])
Row = dict[str, Any]
MERGED = {"ROL005": "REL003", "ROL006": "REL003", "ROL009": "REL005", "ROL015": "REL008"}
REASON = "Merged into Ingredient (ROL002): the product plays the same part in this arrangement, and the verb says what the arrangement is."


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def swap(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, old[:70]
    return text.replace(old, new)


roles: list[Row] = load("roles")
by = {r["id"]: r for r in roles}
ing = by["ROL002"]
for rid in MERGED:
    r = by[rid]
    assert r["status"] == "active"
    for key in ("established_by", "stated_in", "evidence_source_ids"):
        for v in r[key]:
            if v not in ing[key]:
                ing[key].append(v)
    r["status"] = "withdrawn"
    r["withdrawn_reason"] = REASON
ing["definition"] = (
    "A product is an Ingredient while it goes into another product, or may go into one. This is how every product an ingredient ends up in is found, "
    "which ingredients may be replaced by which, which outside organisations may supply them, and which documents declare their properties. "
    "It is not a Made Product, which is defined by what goes into it. A product that goes into no other product and is cleared for none stops being an Ingredient, "
    "and its earlier uses remain on record.")
ing["distinct_need"] = "The capacity of going, or being cleared to go, into another product, which no other role names."
by["ROL008"]["definition"] = swap(by["ROL008"]["definition"],
    "It is not a Permitted Alternative, which stands in for an ingredient and is not measured against.",
    "It is not an Ingredient, which goes into another product and is not measured against.")
save("roles", roles)

verbs: list[Row] = load("verbs")
vb = {v["id"]: v for v in verbs}
v3 = vb["REL003"]
assert (v3["source_role_id"], v3["target_role_id"]) == ("ROL005", "ROL006")
v3["source_role_id"] = v3["target_role_id"] = "ROL002"
v3["name_override"] = "ProductAlternatives"  # both ends are now Ingredient, so the derived view name would clash with REL001
assert vb["REL005"]["source_role_id"] == "ROL009"
vb["REL005"]["source_role_id"] = "ROL002"
assert vb["REL008"]["target_role_id"] == "ROL015"
vb["REL008"]["target_role_id"] = "ROL002"
save("verbs", verbs)

scope: Row = load("scope")
d = scope["model"]["description"]
d = swap(d, "A Made Product is made from Ingredients, and each Ingredient is itself a product.",
         "A Made Product is made from Ingredients, and each Ingredient is itself a product.")
d = swap(d, "A Replaceable Ingredient may be replaced by a Permitted Alternative, and a Claiming Product",
         "An Ingredient may be replaced by another Ingredient, and a Claiming Product")
d = swap(d, "A Bought Material may be sourced from an Authorised Supplier, which is held only as a company.",
         "An Ingredient may be sourced from an Authorised Supplier, which is held only as a company.")
d = swap(d, "A Declaring Document states properties of a Declared Product,", "A Declaring Document states properties of an Ingredient,")
scope["model"]["description"] = d
save("scope", scope)

state: Row = load("state")
m = state["minimality"]
m.append({"pass": state["pass"] + 1, "counts": {**m[-1]["counts"], "roles": 14},
          "merged": ["ROL005 Replaceable Ingredient, ROL006 Permitted Alternative, ROL009 Bought Material and ROL015 Declared Product merged into ROL002 Ingredient"],
          "withdrawn": ["ROL005", "ROL006", "ROL009", "ROL015"], "growth_justified_by": []})
state["pass"] += 1
save("state", state)
print("M05 applied")
