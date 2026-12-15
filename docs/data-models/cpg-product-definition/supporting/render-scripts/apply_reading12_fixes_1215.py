"""Twelfth reading (15 December 2026): its blocking finding and should-fix findings. JSON first.

F1 only an allergen may be possibly present (TRM025, SBJ005); F2 REQ012 is the European Union list; F3 the end of a market period;
F4 the market-difference reading flagged where it is used; F5 summary wording; F6 each assumption marked with its kind (a new field).

Usage: python3 apply_reading12_fixes_1215.py <package-dir>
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


OPEN = "(the design's reading, open: SCQ006)"
KIND: dict[str, str] = {
    "SCA001": "Limit", "SCA002": "Assumption", "SCA003": "Limit", "SCA005": "Design rule", "SCA006": "Assumption", "SCA007": "Design rule",
    "SCA008": "Limit", "SCA009": "Design rule", "SCA010": "Design rule", "SCA012": "Limit", "SCA013": "Design rule", "SCA014": "Assumption",
    "SCA015": "Design rule", "SCA016": "Design rule", "SCA017": "Limit", "SCA018": "Design rule", "SCA019": "Limit", "SCA020": "Design rule",
    "SCA021": "Limit", "SCA022": "Design rule", "SCA023": "Limit", "SCA024": "Limit", "SCA025": "Assumption", "SCA026": "Limit",
    "SCA027": "Limit", "SCA028": "Design rule",
}

scope: dict[str, Any] = load("scope")
ids = {a["id"] for a in scope["assumptions"]}
assert ids == set(KIND), ids ^ set(KIND)
for a in scope["assumptions"]:
    a["kind"] = KIND[a["id"]]
for t in scope["terms"]:
    if t["id"] == "TRM025":
        t["meaning"] = sub(t["meaning"], "A product contains it or only may have it present, and the wording", "A product contains it, and only an allergen can be recorded as merely possibly present. The wording")
    if t["id"] == "TRM009":
        t["meaning"] = sub(t["meaning"], "a recipe whose ingredients or quantities differ between markets, or", f"a recipe whose ingredients or quantities differ between markets {OPEN}, or")
for q in scope["questions_unanswered"]:
    if q["id"] == "SCQ006":
        q["note"] += " The design as drawn assumes the answer is yes."
save("scope", scope)

reqs = load("requirements")
r = one(reqs, "REQ012")
r["statement"] = ("In the European Union every pre-packed product must carry a defined set of information: its name, its ingredients, the allergens among them, the quantity of certain ingredients, the net quantity, "
                  "a date mark, storage and use conditions, the responsible business and its address and, where the market requires it, the country of origin. Other markets set lists of their own (REQ054).")
save("requirements", reqs)

attrs = load("attributes")
a = one(attrs, "ATR082")
a["definition"] = sub(a["definition"], "The last day the product is sold in the market, after which nothing is sold there.",
                      "The last day this period applies. If the product is still on sale, the next period starts the day after; if it is not, nothing is sold there afterwards.")
a = one(attrs, "ATR063")
a["definition"] = sub(a["definition"], "and so does a recipe whose ingredients or quantities differ between markets.", f"and so does a recipe whose ingredients or quantities differ between markets {OPEN}.")
save("attributes", attrs)

subs_ = load("subjects")
b = one(subs_, "SBJ003")
b["definition"] = sub(b["definition"], "each is a different product, with its own formulation.", f"each is a different product, with its own formulation {OPEN}.")
b = one(subs_, "SBJ005")
b["definition"] = sub(b["definition"], "either because it contains it or because it may be present.", "either because it contains it or, for an allergen only, because it may be present.")
b = one(subs_, "SBJ012")
b["definition"] = sub(b["definition"], "including where the cause was a recipe that differs between markets.", f"including where the cause was a recipe that differs between markets {OPEN}.")
save("subjects", subs_)

state: dict[str, Any] = load("state")
s: str = state["summary"]
s = sub(s, "The third and fourth kinds are named as the European Union and the United Kingdom name them; the United States uses other names, set out in 5.6.",
        "Of the five kinds of claim, the European Union and the United Kingdom call the third a health claim and the fourth a claim of lower disease risk; the United States uses other names, set out in 5.6.")
s = sub(s, "Over time, a change to a recipe makes a different product only where it alters",
        "A recipe change makes a different product only if it changes what the pack must show and the business expects customers to notice. In detail, over time a change makes a different product only where it alters")
s = sub(s, "(the design's own reading, see SCQ006)", "(the design's own reading, open point SCQ006 in 2.6)")
state["summary"] = s
save("state", state)
print("applied")
