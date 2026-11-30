"""Apply the decisions of 24 November 2026 to the Product Definition package.

Usage: python3 apply_decisions_1124.py <package-dir>

D1     The model is named "CPG - Product Definition" in DDA as well; the change package carries the rename.
D2     The United Kingdom market includes Northern Ireland. One allergen list (country code GB) covers the whole United Kingdom.
DEC006 A logical product exists only where a product has variants; a product with no variants is simply a product.
DEC002 Acting on a supplier's notice is left out; the notice and what it says are kept as a fixed record.
D4     (render.py) Appendix B is dropped from the lite edition.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG = Path(sys.argv[1])
Row = dict[str, Any]
DATE = "2026-11-24"
BY = "Andrew Bush"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def swap(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, old[:60]
    return text.replace(old, new)


# ------------------------------------------------------------------ source for Northern Ireland
sources: list[Row] = load("sources")
assert not any(s["id"] == "SRC049" for s in sources)
sources.append({
    "id": "SRC049", "title": "Food allergen labelling and information requirements technical guidance",
    "organisation": "Food Standards Agency",
    "url": "https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance",
    "retrieved": DATE, "scope_ids": ["SCI004", "SCI011"], "type": "regulatory",
    "establishes": ("In Northern Ireland the rules for food information are Regulation (EU) No 1169/2011 and the Food Information Regulations (Northern Ireland) 2014. "
                    "The guidance lists the same fourteen allergens for England, Wales and Northern Ireland and describes no variation for Northern Ireland."),
    "why_included": "The regulator's statement of which law applies in Northern Ireland, and that the same fourteen allergens are listed there.",
    "status": "active", "withdrawn_reason": None, "applies": "United Kingdom, including Northern Ireland",
})
save("sources", sources)

reqs: list[Row] = load("requirements")
for r in reqs:
    if r["id"] == "REQ040":
        r["statement"] = ("In the United Kingdom pre-packed food must declare the same fourteen allergens as the European Union. Great Britain applies rules of its own "
                          "and Northern Ireland applies the European Union regulation. A product sold in several markets declares the allergens of each.")
        r["source_ids"] = r["source_ids"] + ["SRC049"]
save("requirements", reqs)

drqs: list[Row] = load("data-requirements")
for d in drqs:
    if d["id"] == "DRQ024":
        d["must_record"] = [m.replace("listed for Great Britain", "listed for the United Kingdom") for m in d["must_record"]]
        d["must_answer"] = [m.replace("in Great Britain", "in the United Kingdom") for m in d["must_answer"]]
        assert "Great Britain" not in json.dumps(d)
save("data-requirements", drqs)

lookups: list[Row] = load("lookups")
for l in lookups:
    if l["id"] == "LKP001":
        l["definition"] = swap(l["definition"], "GB for Great Britain,",
                               "GB for the United Kingdom, Northern Ireland included, which is the country code of the United Kingdom,")
        l["definition"] = swap(l["definition"], "the Great Britain list fourteen", "the United Kingdom list fourteen")
        for v in l["values"]:
            if v["code"].startswith("GB-"):
                v["definition"] = swap(v["definition"], "Great Britain. ", "United Kingdom. ")
        assert "Great Britain" not in json.dumps(l)
save("lookups", lookups)

# ------------------------------------------------------------------ attribute and assumptions
attrs: list[Row] = load("attributes")
for a in attrs:
    if a["id"] == "ATR098":
        a["definition"] = swap(a["definition"],
                               "A product that only goes into other products has neither, because that it is an ingredient is found from the formulations it appears in. ",
                               "A product with no variants is simply a product and has neither, and that a product is an ingredient is found from the formulations it appears in. ")
save("attributes", attrs)

scope: Row = load("scope")
for a in scope["assumptions"]:
    if a["id"] == "SCA014":
        a["statement"] = ("The United Kingdom is one market and includes Northern Ireland. It keeps one allergen list of fourteen foods, under the country code GB, "
                          "which applies in Northern Ireland as in Great Britain. The law differs: Northern Ireland applies Regulation (EU) No 1169/2011 and "
                          "Great Britain its own rules. The design holds no separate entry for Northern Ireland, so a pack rule that differs for Northern Ireland alone is not held.")
    if a["id"] == "SCA008":
        a["statement"] = swap(a["statement"], "the European Union and the United Kingdom, and no others.",
                              "the European Union and the United Kingdom, which includes Northern Ireland, and no others.")
    if a["id"] == "SCA018":
        a["statement"] = swap(a["statement"], "That a product is an Ingredient is a role found from the formulations it appears in, and is not recorded as a kind.",
                              "A logical product exists only where a product has variants, and a product with no variants is simply a product with no kind recorded. "
                              "That a product is an Ingredient is a role found from the formulations it appears in, and is not recorded as a kind.")
for q in scope.get("withdrawn_items", []):
    if q["id"] == "SCQ004":
        q["withdrawn_reason"] = "Settled: the United Kingdom is one market that includes Northern Ireland, and keeps one allergen list."
save("scope", scope)

# ------------------------------------------------------------------ state: decisions and test case wording
state: Row = load("state")
for sc in state["scenarios"]:
    if "in Great Britain" in sc["question"]:
        sc["question"] = sc["question"].replace("in Great Britain", "in the United Kingdom")
for d in state["decisions"]:
    if d["id"] == "DEC002":
        d.update({"status": "decided", "by": BY, "date": DATE,
                  "decision": ("Acting on a supplier's notice is left to supplier management. The design keeps the notice and what it says as a fixed record, "
                               "and the model holds only what is correct.")})
    if d["id"] == "DEC006":
        d.update({"status": "decided", "by": BY, "date": DATE,
                  "decision": ("A logical product exists only where a product has variants. A product with no variants is simply a product, with no kind recorded.")})
save("state", state)
print("decisions applied")
