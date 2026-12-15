"""Added sugars as a yes or no fact of a product (15 December 2026): JSON first.

Sources, a business requirement, a data requirement, one attribute on the consumer goods definition,
the term, the assumption and the test cases. The amount stays a nutrition value (DRQ009).

Usage: python3 apply_added_sugars_1215.py <package-dir>
"""
from __future__ import annotations

import copy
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


# --- sources
sources: list[dict[str, Any]] = load("sources")
S: dict[str, dict[str, Any]] = {s["id"]: s for s in sources}
assert "SRC075" not in S and "SRC076" not in S
s75 = copy.deepcopy(S["SRC074"])
s75.update({
    "id": "SRC075",
    "title": "21 CFR 101.60: nutrient content claims for the calorie content of foods",
    "organisation": "United States",
    "url": "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-101/subpart-D/section-101.60",
    "scope_ids": ["SCI004", "SCI011"],
    "type": "regulatory",
    "establishes": "A food may be described as having no sugars put in, without sugars put in or with no sugar put in only if no sugar, and no ingredient that contains sugar such as jam, jelly or concentrated fruit juice, is put in during processing or packaging, the process does not raise the food's sugar above what its ingredients hold, and the food it resembles normally contains sugars put in.",
    "why_included": "The condition a claim of no sugars put in rests on in the United States.",
})
s76 = copy.deepcopy(S["SRC074"])
s76.update({
    "id": "SRC076",
    "title": "Regulation (EC) No 1924/2006, Annex: nutrition claims and the conditions applying to them",
    "organisation": "European Union and United Kingdom (retained law)",
    "url": "https://www.legislation.gov.uk/eur/2006/1924/annex",
    "scope_ids": ["SCI004"],
    "type": "regulatory",
    "establishes": "A claim that a food has no sugars put in may be made only where the product contains no sweetening mono- or disaccharides and no other food used for its sweetening properties.",
    "why_included": "The condition a claim of no sugars put in rests on in the European Union and the United Kingdom.",
})
sources += [s75, s76]
save("sources", sources)

# --- business requirement
reqs: list[dict[str, Any]] = load("requirements")
r56 = next(r for r in reqs if r["id"] == "REQ056")
r59 = copy.deepcopy(r56)
r59.update({
    "id": "REQ059",
    "statement": ("A food may be described as having no sugars put in only where no sugar has been put into it during making or packing and none of its ingredients brings sugar in, such as jam, jelly or concentrated fruit juice. "
                  "In the United States the food it resembles must normally contain sugars put in. In the European Union and the United Kingdom the test is that it contains no sweetening sugars and no other food used for its sweetening properties."),
    "source_ids": ["SRC075", "SRC076", "SRC070"],
})
reqs.append(r59)
save("requirements", reqs)

# --- data requirements
drqs: list[dict[str, Any]] = load("data-requirements")
D: dict[str, dict[str, Any]] = {d["id"]: d for d in drqs}
assert "DRQ034" not in D
D["DRQ009"]["must_answer"][2] = "How much of this product's sugars were put in?"
d34 = copy.deepcopy(D["DRQ008"])
d34.update({
    "id": "DRQ034",
    "business_requirement_ids": ["REQ059", "REQ057"],
    "must_record": ["For each product and ingredient, whether sugars are put into it, as a yes or no"],
    "must_answer": ["Does this product contain sugars put in, and which of its ingredients bring them?",
                    "May this pack claim that it has no sugars put in?"],
    "temporality": "as-at",
    "must_prevent": ["A claim of no sugars put in on a product that has an ingredient with sugars put in"],
    "prevent_how": ["Each product and ingredient is recorded as having sugars put in or not, so the ingredients that bring them can be listed against a claim that there are none."],
    "prevent_resolution": [{"must_prevent_index": 0, "expressed_by": "composition", "artefact_id": "REL001"}],
})
drqs.append(d34)
save("data-requirements", drqs)

# --- attribute and its concept
attrs: list[dict[str, Any]] = load("attributes")
a98 = next(a for a in attrs if a["id"] == "ATR098")
a120 = copy.deepcopy(a98)
a120.update({
    "id": "ATR120",
    "code": "ProductCPGDefinitionHasSugarsPutIn",
    "definition": ("Whether sugars are put into the product during making or packing, or come into it through an ingredient that has sugar put in, such as jam, syrup or concentrated fruit juice. "
                   "Yes means they do; no means none do. It says nothing of how much, which is the nutrition value. "
                   "It is empty for a grouping of variants, which has no recipe of its own, and until the regulatory lead has judged it. "
                   "This fact is kept in this one place for a product."),
    "datatype": "BOOLEAN",
    "lookup_id": None,
    "nature": "observed",
    "derived_from": [],
    "temporality": "as-at",
    "mandatory": False,
    "critical": True,
    "data_requirement_ids": ["DRQ034"],
    "evidence_source_ids": ["SRC075", "SRC076", "SRC070"],
    "reuse_search": "The parent is new to DDA, so it holds no attributes yet. No other attribute in this model holds this fact. The amount of sugars put in is a nutrition value and a different fact.",
})
attrs.append(a120)
save("attributes", attrs)

subs: list[dict[str, Any]] = load("subjects")
b22 = next(s for s in subs if s["id"] == "SBJ022")
b22["definition"] = sub(b22["definition"], "such as the name the law requires on its pack and how much its pack contains;",
                        "such as the name the law requires on its pack, how much its pack contains and whether sugars are put into it;")
b22["data_requirement_ids"].append("DRQ034")
for sid in ("SRC075", "SRC076"):
    b22["evidence_source_ids"].append(sid)
save("subjects", subs)

# --- scope: the term and the assumption
scope: dict[str, Any] = load("scope")
for t in scope["terms"]:
    if t["id"] == "TRM016":
        t["meaning"] = ("In the United States, the sugars put into a food during making or packaged as such, within the total sugars. Sugars naturally in the food are not part of them. "
                        "Whether a product or ingredient has any is a yes or no, and how much is a nutrition value.")
        t["held_as"] = ["SBJ022", "ATR120", "LKP003", "SBJ006"]
        t["defined_by"] = ["REQ057", "REQ059"]
        t["data_requirements"] = ["DRQ009", "DRQ034"]
for a in scope["assumptions"]:
    if a["id"] == "SCA024":
        a["statement"] = ("Whether the sugars an ingredient brings count as put in, for a given finished product, is judged by the regulatory lead from the United States rule. "
                          "The design holds that judgement as a yes or no for each product and ingredient, the declared amount and how it was arrived at, and does not work any of them out.")
save("scope", scope)

# --- test cases
st: dict[str, Any] = load("state")
sc = st["scenarios"]
n48 = next(s for s in sc if s["id"] == "SCN048")
n48["question"] = "How much of this product's sugars were put in?"
n48["path"] = ["SBJ006", "ATR037", "ATR038", "ATR103", "ATR104", "ATR039"]
sc.append({
    "id": "SCN049",
    "question": "Does this product contain sugars put in, which of its ingredients bring them, and may its pack claim that it has none?",
    "data_requirement_ids": ["DRQ034"],
    "kind": "designed",
    "as_at": "as-at",
    "path": ["REL001", "SBJ022", "ATR120", "SBJ019", "SBJ008", "ATR048", "ATR051"],
    "result": "pass",
    "reason": "",
})
save("state", st)
print("applied: sugars put in as a yes or no")
