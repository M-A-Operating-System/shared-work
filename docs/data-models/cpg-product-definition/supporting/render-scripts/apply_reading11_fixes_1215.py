"""Eleventh reading (15 December 2026): the factual and wording findings. JSON first.

1 nutrition market form (SCA028); 2 a market period and its dates (ATR081, SCA005); 3 part-made goods (REQ001, SBJ001);
7 allergens and substances definition; 8 nutrition value definition; 9 'label item' throughout.

Usage: python3 apply_reading11_fixes_1215.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
SKIP = {"dda-changeset.json", "validation.json", "derived.json", "baseline.json"}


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
    if a["id"] == "SCA028":
        a["statement"] = sub(a["statement"], "is typed as the lists name it and is not checked", "is typed in full, as the attribute states, and is not checked")
    if a["id"] == "SCA005":
        a["statement"] = sub(a["statement"], "The items on a pack and the claims it makes are dated through the market they belong to, so a change to either within a market starts a new period for that market.",
                             "The items on a pack and the claims it makes are dated through the market period they belong to: where either changes within a market, the market is held as a new period from the day the change applies, and its channels belong to the period they were entered under.")
save("scope", scope)

attrs = load("attributes")
a = one(attrs, "ATR081")
a["definition"] = sub(a["definition"], "The first day the product is on sale in the market, from which its pack items and claims for that market apply.",
                      "The first day of the period: the day the product goes on sale in the market, or the day a change to its label items or claims applies. From this day the label items and claims held for the period apply.")
save("attributes", attrs)

reqs = load("requirements")
r = one(reqs, "REQ001")
r["statement"] = sub(r["statement"], "or both. The exception", "or both. A part-made good the organisation makes and uses itself is also a product. The exception")
save("requirements", reqs)

subs_ = load("subjects")
b = one(subs_, "SBJ001")
b["definition"] = sub(b["definition"], "for each ingredient or packaging item it buys to make one, and for each logical product",
                      "for each ingredient or packaging item it buys to make one, for each part-made good it makes and uses itself, and for each logical product")
b = one(subs_, "SBJ005")
b["definition"] = sub(b["definition"], "and an ingredient has one for each market list it is used under.", "and an ingredient has an entry for each market whose list its allergens or substances come from.")
b["definition"] = sub(b["definition"], "Whether an entry comes from an ingredient is worked out from what the ingredients carry and is never typed in, so one that a product's entries leave off can be seen.",
                      "Whether an entry comes from an ingredient is worked out from what the ingredients carry and is never typed in. Because each ingredient's entries are kept, an allergen that the product's own entries leave out can be found by comparing them.")
b = one(subs_, "SBJ006")
b["definition"] = sub(b["definition"], "There is one of these for each nutrient value shown on a pack, for each way it was arrived at.",
                      "There is one of these for each declared or calculated nutrient value of a product or ingredient, for each market, way of arriving at it, reference amount and period.")
save("subjects", subs_)

# 'label item' throughout, in the artefacts the document is projected from
for f in sorted(PKG.glob("*.json")):
    if f.name in SKIP:
        continue
    text = f.read_text()
    new = text.replace("pack items", "label items").replace("pack item", "label item")
    if new != text:
        f.write_text(new)
print("applied")
