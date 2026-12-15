"""Thirteenth reading (15 December 2026): factual and clarity findings. JSON first.

F01 recipe difference scope (REQ035, SCA010); F02 REQ058 reason; F03 certification mark (REQ052); F04 presence list; F05 channels in a period;
F07 limits not called assumptions; F09 open identity point in the limits; F11 identity paragraph; F12 shorter SBJ005; F13 resulting product.

Usage: python3 apply_reading13_fixes_1215.py <package-dir>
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


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"expected exactly one match for: {old[:90]!r} (found {text.count(old)})"
    return text.replace(old, new)


def items(data: Any) -> list[dict[str, Any]]:
    return data if isinstance(data, list) else next(v for v in data.values() if isinstance(v, list))


def one(data: Any, ident: str) -> dict[str, Any]:
    hits = [x for x in items(data) if x["id"] == ident and x.get("status") != "withdrawn"]
    assert len(hits) == 1, ident
    return hits[0]


scope: dict[str, Any] = load("scope")
for a in scope["assumptions"]:
    if a["id"] == "SCA010":
        a["statement"] = sub(a["statement"], "A product that differs in recipe is a different product and is not one of the variants of the original.",
                             "A product whose recipe differs in a way that makes it a different product (requirements REQ009 and REQ058) is not one of the variants of the original.")
    if a["id"] == "SCA005":
        a["statement"] = sub(a["statement"], "and its channels belong to the period they were entered under.",
                             "and each period holds its own label items, claims and channels. A channel keeps its own dates for opening and closing within its period.")
for q in scope["questions_unanswered"]:
    if q["id"] == "SCQ004":
        q["note"] = sub(q["note"], "(assumption SCA019)", "(limit SCA019)")
save("scope", scope)

reqs = load("requirements")
r = one(reqs, "REQ035")
r["statement"] = sub(r["statement"], "A product that differs in recipe is a different product and is not grouped with the original as a variant.",
                     "A product whose recipe differs in a way that makes it a different product (REQ009 and REQ058) is not grouped with the original as a variant.")
r = one(reqs, "REQ058")
r["statement"] = sub(r["statement"], "because the ingredients each pack declares, or their order, then differ.", "because what each pack must declare about the ingredients, their order or their quantities then differs.")
r = one(reqs, "REQ052")
r["statement"] = sub(r["statement"], "or a certification mark that matters to the buyer makes a different product, whatever the recipe.",
                     "or a certification mark that matters to the buyer, put on the pack or taken off it, makes a different product, whatever the recipe.")
save("requirements", reqs)

lks = load("lookups")
for l in items(lks):
    if l["id"] == "LKP018":
        l["definition"] = sub(l["definition"], "Only an allergen can be only possibly present, and only a contained entry brings a statement.",
                              "Only an allergen can be only possibly present. Only a contained entry brings the wording a market requires for a substance; an allergen that may be present brings only the voluntary precautionary statement.")
save("lookups", lks)

subs_ = load("subjects")
b = one(subs_, "SBJ005")
b["definition"] = sub(b["definition"], "Allergens are the first kind. The others are added sugars, sweeteners, aspartame, polyols, liquorice, caffeine, plant sterols and the gas a pack is filled with. ", "")
b = one(subs_, "SBJ012")
b["definition"] = sub(b["definition"], "and a different product that results is a product of its own.",
                      "and a different product that results is a product of its own, named through the Successor field on DDA's general record for the item (SCO011) and not here.")
save("subjects", subs_)

state: dict[str, Any] = load("state")
s: str = state["summary"]
s = sub(s, "A recipe change makes a different product only if it changes what the pack must show and the business expects customers to notice. In detail, over time a change makes a different product only where it alters",
        "Over time, a change to a recipe makes a different product only where it alters")
s = sub(s, "(the design's own reading, open point SCQ006 in 2.6)", "(the design's own reading, open point SCQ006)")
s = sub(s, "(assumption SCA027)", "(SCA027)")
s = sub(s, "(assumptions SCA017, SCA023, SCA024 and SCA026)", "(SCA017, SCA023, SCA024 and SCA026)")
s = sub(s, "(assumption SCA019)", "(SCA019)")
s = sub(s, "(assumptions SCA012 and SCA014)", "(SCA012 and SCA014)")
s = sub(s, "(assumption SCA021)", "(SCA021)")
s = sub(s, "- Identity: a product replaced by two products",
        "- Identity: whether a recipe that differs between markets is held as two products is not yet confirmed (SCQ006); if the answer is no, the design needs the market for each formulation version. "
        "A product replaced by two products")
state["summary"] = s
save("state", state)
print("applied")
