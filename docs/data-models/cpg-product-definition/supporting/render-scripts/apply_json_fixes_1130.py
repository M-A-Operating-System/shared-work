"""JSON fixes from the 30 November 2026 reading of the document as a client deliverable.

Usage: python3 apply_json_fixes_1130.py <package-dir>

1  Summary (section 1.3) is held in state.json and rendered from it; rewritten for the consumer goods definition, health claims and kinds.
2  "product definition" (the grouping above versions) becomes "logical product", so the model name is not also a concept name.
3  Claims and net-content evidence (E01, E02, E04, E05): sources outside the three markets withdrawn; primary rules cited; types corrected.
4  M07 comparator category; M09 CASE removed from the shared unit list; S01 stated limit; SCQ005 stated as a limit (SCA021).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG = Path(sys.argv[1])
Row = dict[str, Any]
DATE = "2026-11-30"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def swap(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, old[:60]
    return text.replace(old, new)


def walk(node: Any, old: str, new: str, counter: list[int]) -> Any:
    if isinstance(node, str):
        counter[0] += node.count(old)
        return node.replace(old, new)
    if isinstance(node, list):
        return [walk(n, old, new, counter) for n in node]
    if isinstance(node, dict):
        return {k: walk(v, old, new, counter) for k, v in node.items()}
    return node


# ------------------------------------------------------------------ 2 terminology
for name in ("scope", "requirements", "data-requirements", "subjects", "roles", "verbs", "attributes", "lookups", "state"):
    data = load(name)
    n = [0]
    data = walk(data, "product definition", "logical product", n)
    save(name, data)
    if n[0]:
        print(f"{name}: {n[0]} wording changes")

# ------------------------------------------------------------------ 3 sources
sources: list[Row] = load("sources")
assert not any(s["id"] == "SRC056" for s in sources)


def src(n: int, title: str, org: str, url: str, typ: str, applies: str, establishes: str, why: str, scopes: list[str]) -> Row:
    return {"id": f"SRC{n:03d}", "title": title, "organisation": org, "url": url, "retrieved": DATE, "scope_ids": scopes, "type": typ,
            "establishes": establishes, "why_included": why, "status": "active", "withdrawn_reason": None, "applies": applies}


sources += [
    src(56, "Regulation (EU) No 1169/2011, Annex VII, Part A", "UK Government (legislation.gov.uk)", "https://www.legislation.gov.uk/eur/2011/1169/annex/VII",
        "regulatory", "European Union and United Kingdom",
        "Ingredients that make up less than 2% of the finished product may be listed in a different order after the other ingredients.",
        "The rule behind the order ingredients are listed in, and the exception for small amounts.", ["SCI004"]),
    src(57, "Regulation (EC) No 1924/2006, Chapter III: nutrition claims", "UK Government (legislation.gov.uk)", "https://www.legislation.gov.uk/eur/2006/1924/chapter/III",
        "regulatory", "European Union and United Kingdom",
        ("Nutrition claims are permitted only if they are listed in the Annex and meet its conditions. A comparison may be made only between foods of the same category, "
         "taking account of a range of foods of that category, stating the difference in the quantity of a nutrient or the energy value, and relating to the same quantity of food."),
        "The conditions a nutrition claim must meet, and what a comparison must hold.", ["SCI004"]),
    src(58, "Regulation (EC) No 1924/2006, Article 7: nutrition labelling", "UK Government (legislation.gov.uk)", "https://legislation.gov.uk/eur/2006/1924/article/7/data.xht",
        "regulatory", "European Union and United Kingdom",
        ("Nutrition labelling is mandatory for a product that carries a nutrition or health claim, and the amount of any substance a claim relates to must be declared "
         "in the same field of vision."),
        "That a claim obliges the label to carry the figure behind it.", ["SCI004"]),
    src(59, "21 CFR 101.13: nutrient content claims, general principles", "Legal Information Institute, Cornell Law School (text of the regulation)",
        "https://www.law.cornell.edu/cfr/text/21/101.13", "regulatory", "United States",
        ("A nutrient content claim may not appear on a label unless it is made in accordance with the regulation. A relative claim must name the reference food and state "
         "the percentage or fraction by which the labelled food differs, and nutrition labelling must be provided for any food for which such a claim is made."),
        "The conditions a nutrient content claim must meet in the United States, and what a comparison must state.", ["SCI004"]),
    src(60, "GTIN decision support tool: declared net content", "GS1", "https://gs1.org/1/gtinrules/en/rule/266/declared-net-content",
        "standard", "Global GS1 rules",
        "A new GTIN is required for any increase or decrease in the legally required declared net content of a trade item.",
        "The identity rule for a change to the net quantity of a product.", ["SCI001"]),
]
for s in sources:
    if s["id"] in ("SRC004", "SRC005", "SRC008", "SRC045"):
        s["type"] = "practitioner"
    if s["id"] in ("SRC012", "SRC013", "SRC014"):
        s["status"] = "withdrawn"
        s["withdrawn_reason"] = ("Outside the three markets covered. Replaced by Regulation (EC) No 1924/2006 (SRC057, SRC058), 21 CFR 101.13 (SRC059) "
                                 "and the European Food Information Resource page (SRC011).")
save("sources", sources)

replace_map: dict[str, list[str]] = {"SRC012": ["SRC011"], "SRC013": ["SRC057", "SRC059"], "SRC014": ["SRC057", "SRC059"]}


def remap(ids: list[str]) -> list[str]:
    out: list[str] = []
    for i in ids:
        for j in replace_map.get(i, [i]):
            if j not in out:
                out.append(j)
    return out


for name in ("attributes", "lookups", "subjects", "verbs", "roles", "data-requirements", "requirements"):
    data = load(name)
    for row in data:
        for key in ("evidence_source_ids", "source_ids"):
            if key in row and set(row[key]) & set(replace_map):
                row[key] = remap(row[key])
    save(name, data)

reqs: list[Row] = load("requirements")
for r in reqs:
    if r["id"] == "REQ004":
        r["source_ids"] = ["SRC056"] + r["source_ids"]
    if r["id"] == "REQ009":
        r["source_ids"] = r["source_ids"] + ["SRC060"]
    if r["id"] == "REQ015":
        r["source_ids"] = ["SRC011"]
    if r["id"] == "REQ017":
        r["source_ids"] = ["SRC057", "SRC058", "SRC059"]
    if r["id"] == "REQ018":
        r["statement"] = ("A claim that compares a product with others requires a named comparator and a defined difference, and the comparison is made within the same category "
                          "of foods, taking account of a range of foods of that category.")
        r["source_ids"] = ["SRC057", "SRC059"]
save("requirements", reqs)

# ------------------------------------------------------------------ 4 design findings
attrs: list[Row] = load("attributes")
for a in attrs:
    if a["id"] == "ATR008":
        a["definition"] = swap(a["definition"], "a food composition database. ",
                               "a food composition database. The basis also says the category of foods the comparison is made within and the range of foods taken into account. ")
        a["evidence_source_ids"] = remap(a["evidence_source_ids"] + ["SRC057"])
save("attributes", attrs)

lookups: list[Row] = load("lookups")
for l in lookups:
    if l["id"] == "LKP009":
        assert any(v["code"] == "CASE" for v in l["values"])
        l["values"] = [v for v in l["values"] if v["code"] != "CASE"]
save("lookups", lookups)

scope: Row = load("scope")
for a in scope["assumptions"]:
    if a["id"] == "SCA012":
        a["statement"] += (" The design records a language for each label item, but does not say which pack, in which language, is for which member country.")
q = next(x for x in scope["questions_unanswered"] if x["id"] == "SCQ005")
scope["questions_unanswered"] = [x for x in scope["questions_unanswered"] if x["id"] != "SCQ005"]
scope.setdefault("withdrawn_items", []).append({**q, "status": "withdrawn",
    "withdrawn_reason": "Stated as a limit in SCA021: the general Master record holds one successor."})
scope["assumptions"].append({"id": "SCA021", "statement": ("The general Master record holds one successor for a record. A product that is split into two would need a general link between records, "
                                                           "which is held neither here nor on that record.")})
save("scope", scope)

# ------------------------------------------------------------------ 1 summary
state: Row = load("state")
state["summary"] = (
    "This design covers what a food or beverage product is, what goes into it, where it is sold, what it must be, how long it lasts, who may supply its ingredients "
    "and what may be said about it on pack. The formulation, meaning the list of what goes into a product and how much, is at its heart. The order ingredients are listed in, "
    "the allergens, the nutrition values and the claims on a pack all follow from the formulation, so a change to it shows which labels and claims it reaches. "
    "Where an ingredient is bought in already made, the design relies on what the supplier declares is inside it, and records who declared it and whether it was checked."
    "\n\n"
    "Products are held in two layers. Each size, pack and recipe is a product in its own right, with its own identifiers, formulation, allergens and label. "
    "A logical product above them groups the versions that belong together and is never made, bought or sold itself. It exists only where there are versions to group, "
    "and a product with no versions is simply a product. Product is used by every industry, so the facts only a consumer goods product has sit in its consumer goods definition, "
    "which says whether the product is a logical product or a local one, a version that can be sold. Whether a product is an ingredient is found from the formulations it appears in. "
    "A product is listed in markets, each named by a country or by a wider region, and the items on its pack, the claims it makes and the sales channels it uses hang from that listing. "
    "A claim is a nutrition claim, a comparison, a health claim or a claim of lower disease risk, and holds the authorisation it relies on where one is needed. "
    "The design covers three markets, the United States, the European Union and the United Kingdom, which includes Northern Ireland, and no others. "
    "It holds a market as a value in its lists, so it extends to any other country or wider region without a change of structure, but none is included here by choice."
    "\n\n"
    "The design has four stated limits. It cannot say what is inside a bought-in ingredient beyond what the supplier declares. It finds every product that uses a recalled ingredient "
    "but not which batches. Batches, factories and the places inside them down to the shop floor, supplier sites and supply chain detail belong to the proposed CPG Manufacturing and "
    "Supply Chain model. It keeps a shelf life for each product and does not work one out from the shelf lives of its ingredients, because none of the sources describe a rule for doing so. "
    "It holds the authorisation a health claim relies on and does not check it against a register."
)
save("state", state)
print("json fixes applied")
