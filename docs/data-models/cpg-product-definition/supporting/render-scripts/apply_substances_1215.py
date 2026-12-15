"""Allergens and other flagged substances in one concept (15 December 2026): JSON first.

Product Allergens becomes Product Allergens And Substances. Sugars put in stops being a field of its own
(ATR120 is withdrawn) and becomes a value in the substance list, with sweeteners, aspartame, polyols,
liquorice, caffeine, plant sterols and protective gas. The statement a market requires is held with the value.

Usage: python3 apply_substances_1215.py <package-dir>
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
NEW_CONCEPT = "ProductAllergensAndSubstances"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"expected exactly one match for: {old[:90]!r} (found {text.count(old)})"
    return text.replace(old, new)


def by_id(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {i["id"]: i for i in items}


# ---------------------------------------------------------------- sources
sources: list[dict[str, Any]] = load("sources")
S = by_id(sources)
assert "SRC077" not in S
s77 = copy.deepcopy(S["SRC074"])
s77.update({
    "id": "SRC077", "title": "Regulation (EU) No 1169/2011, Annex III: foods that need further particulars on the label",
    "organisation": "European Union and United Kingdom (retained law)", "url": "https://www.legislation.gov.uk/eur/2011/1169/annex/III",
    "scope_ids": ["SCI004"], "type": "regulatory",
    "establishes": ("Six kinds of food need further particulars on the label: those packaged in certain gases; those with sweeteners, aspartame or more than 10% polyols; "
                    "those with glycyrrhizinic acid (liquorice); drinks and foods with caffeine; those with plant sterols or stanols put in; and frozen meat and fish, which show the date of freezing. "
                    "Each has a statement that depends on what is in the food."),
    "why_included": "The statements a pack carries because of what is in the food, in the European Union and the United Kingdom.",
})
s78 = copy.deepcopy(S["SRC074"])
s78.update({
    "id": "SRC078", "title": "21 CFR 172.804: aspartame", "organisation": "United States",
    "url": "https://www.law.cornell.edu/cfr/text/21/172.804", "scope_ids": ["SCI004"], "type": "regulatory",
    "establishes": "A food that holds aspartame must carry the statement 'Phenylketonurics: contains phenylalanine', prominently, in bold type on a contrasting background, on the principal display panel or the information panel.",
    "why_included": "The statement a pack carries because of what is in the food, in the United States.",
})
sources += [s77, s78]
save("sources", sources)

# ---------------------------------------------------------------- requirements
reqs: list[dict[str, Any]] = load("requirements")
r56 = next(r for r in reqs if r["id"] == "REQ056")
r60, r61 = copy.deepcopy(r56), copy.deepcopy(r56)
r60.update({"id": "REQ060", "source_ids": ["SRC077"], "statement": (
    "In the European Union and the United Kingdom a food carries a statement because of what is in it: 'with sweetener(s)' beside its name where it holds a sweetener, and 'with sugar(s) and sweetener(s)' where sugars are put in as well; "
    "a statement that it is a source of phenylalanine where it holds aspartame; a warning of laxative effects where more than a tenth of it is polyols; 'contains liquorice', with a stronger warning at higher levels; "
    "a caffeine warning for drinks above 150 mg/l and for other food with caffeine put in for a physiological purpose; a statement, an amount and warnings where plant sterols or stanols are put in; "
    "and 'packaged in a protective atmosphere' where a packaging gas is used.")})
r61.update({"id": "REQ061", "source_ids": ["SRC078"], "statement": (
    "In the United States a food that holds aspartame must carry the statement 'Phenylketonurics: contains phenylalanine', in bold type on a contrasting background, on the front of the pack or its information panel.")})
reqs += [r60, r61]
save("requirements", reqs)

# ---------------------------------------------------------------- data requirements
drqs: list[dict[str, Any]] = load("data-requirements")
D = by_id(drqs)
D["DRQ034"].update({
    "business_requirement_ids": ["REQ057", "REQ059", "REQ060", "REQ061"],
    "must_record": [
        "Each substance other than an allergen that a market asks to be flagged, such as sugars put in, a sweetener, aspartame, liquorice, caffeine or plant sterols, for each product and ingredient in each market, and whether it is contained or only may be present",
        "For each such substance in a market, the statement the market requires because of it",
    ],
    "must_answer": [
        "Which statements must this pack carry because of what is in it?",
        "Does this product contain sugars put in, and which of its ingredients bring them?",
        "May this pack claim that it has no sugars put in?",
    ],
    "must_prevent": [
        "A claim of no sugars put in on a product that has an ingredient with sugars put in",
        "A required statement that differs from one product to another for the same substance in the same market",
    ],
    "prevent_how": [
        "Each product and ingredient has an entry for each substance it contains, so the ingredients that bring sugars in can be listed against a claim that there are none.",
        "The statement is held once with the value in the list of substances, not typed for each product.",
    ],
    "prevent_resolution": [
        {"must_prevent_index": 0, "expressed_by": "composition", "artefact_id": "REL001"},
        {"must_prevent_index": 1, "expressed_by": "lookup", "artefact_id": "LKP001"},
    ],
})
D["DRQ029"]["must_record"] = ["For each allergen or substance a product declares in a market, whether the product contains it or it may be present",
                              "How the allergen or substance came to be associated with the product, in plain words"]
D["DRQ029"]["must_answer"][0] = "Which allergens and substances does this product contain, and which may it contain, in this market?"
D["DRQ029"]["must_answer"][1] = "Why does this product carry this allergen or substance?"
D["DRQ029"]["must_prevent"] = ["The same allergen or substance shown as both contained and possibly present for one product in one market"]
D["DRQ029"]["prevent_how"] = ["A product has at most one entry for each allergen or substance in a market at any one time, and each entry has one status."]
save("data-requirements", drqs)

# ---------------------------------------------------------------- the concept and its attributes
subs: list[dict[str, Any]] = load("subjects")
SB = by_id(subs)
b5 = SB["SBJ005"]
b5["code"] = NEW_CONCEPT
b5["definition"] = (
    "There is one of these for each allergen, or other substance a market asks to be flagged, that a product declares in a market, either because it contains it or because it may be present. "
    "The allergen or substance is a value from the list for that market, so a product sold in two markets has an entry for each. Allergens are the first kind. The others are sugars put in, sweeteners, aspartame, polyols, liquorice, caffeine, plant sterols and the gas a pack is filled with. "
    "You can rely on it to say which are declared, whether each is contained or only may be present, how each came to be associated with the product, whether it is known only because a supplier said so, and which statement the market requires because of it, which is held with the value in the list. "
    "An ingredient has its own entries, one for each market list it is used under. The business enters them. The design then lists, for any product, what its ingredients carry, so one that the product's declaration leaves off can be seen. "
    "It is not the production line or the factory that cross-contact arises in, which belong to the manufacturing model.")
b5["distinct_need"] = "Holds the allergens and other flagged substances of a product, whether each is contained or may be present, and where each comes from, which no other concept does."
b5["reuse_search"] = b5["reuse_search"].replace("holds the allergens a product declares", "holds the allergens or flagged substances a product declares")
b5["data_requirement_ids"] = sorted(set(b5["data_requirement_ids"] + ["DRQ034"]))
b5["evidence_source_ids"] = sorted(set(b5["evidence_source_ids"] + ["SRC077", "SRC078", "SRC070"]))
b22 = SB["SBJ022"]
b22["definition"] = sub(b22["definition"], "how much its pack contains and whether sugars are put into it;", "how much its pack contains;")
b22["data_requirement_ids"].remove("DRQ034")
for sid in ("SRC075", "SRC076"):
    b22["evidence_source_ids"].remove(sid)
save("subjects", subs)

attrs: list[dict[str, Any]] = load("attributes")
A = by_id(attrs)
for a in attrs:
    if a["subject_id"] == "SBJ005":
        assert a["code"].startswith("ProductAllergens")
        a["code"] = a["code"].replace("ProductAllergens", NEW_CONCEPT, 1)
A["ATR034"]["definition"] = "The allergen or other substance the product declares for a market, named by the food or substance it is. The value says which market's list it belongs to. This fact is kept in this one place for a product's allergen or substance."
A["ATR035"]["definition"] = ("Whether the allergen or substance is carried into the product by one of its ingredients, worked out from what its ingredients carry. "
                             "For example, a biscuit declares wheat as contained and milk as possibly present because of a shared production line. Its flour carries wheat, so wheat is from an ingredient; no ingredient carries milk, so milk is not. "
                             "Sugars put in work the same way: a jam in the recipe brings them. This fact is kept in this one place for a product's allergen or substance. It is worked out and never typed in.")
A["ATR036"]["definition"] = "Whether the allergen or substance is known only because a supplier declared it, rather than worked out from what the organisation holds. This fact is kept in this one place for a product's allergen or substance."
A["ATR093"]["definition"] = "Whether the product contains the allergen or substance, or it may be present through cross-contact that cannot be avoided. This fact is kept in this one place for an allergen or substance entry."
A["ATR094"]["definition"] = ("How the allergen or substance came to be associated with the product, in plain words: for example, that it comes from the lecithin in the coating, or that a production line is shared with a nut product. "
                             "This fact is kept in this one place for an allergen or substance entry.")
A["ATR109"]["definition"] = "The first day this entry applies, so that the entry in force on a past date can be read. This fact is kept in this one place for an allergen or substance entry."
A["ATR110"]["definition"] = "The last day this entry applies. It is empty while the entry is still in force. This fact is kept in this one place for an allergen or substance entry."
for aid in ("ATR034", "ATR035", "ATR093"):
    A[aid]["data_requirement_ids"] = sorted(set(A[aid]["data_requirement_ids"] + ["DRQ034"]))
    A[aid]["evidence_source_ids"] = sorted(set(A[aid]["evidence_source_ids"] + ["SRC077", "SRC078"]))
A["ATR120"]["status"] = "withdrawn"
A["ATR120"]["withdrawn_reason"] = "Sugars put in is held as a value in the list of allergens and substances, like an allergen, and not as a field of its own on the consumer goods definition."
save("attributes", attrs)

# ---------------------------------------------------------------- lists
lks: list[dict[str, Any]] = load("lookups")
LK = by_id(lks)
l1 = LK["LKP001"]
l1["code"] = "ProductFoodBevAllergensAndSubstances"
l1["definition"] = (
    "The allergens a product must declare, and the other substances whose presence a market asks the pack to flag, listed for each market that requires them. "
    "Every value carries its market as a prefix, US for the United States, EU for the European Union and GB for the United Kingdom, Northern Ireland included, so the same one appears once for each market. "
    "Each allergen is one of the foods in the universal list of allergens, or the group of foods the market names together, so the same food is recognised in every market. "
    "A substance that is not an allergen carries in its definition the statement the market requires because it is present. "
    "The United States list has nine allergens and two substances, the European Union list fourteen allergens and eight substances, and the United Kingdom list fourteen allergens and eight substances.")
l1["data_requirement_ids"] = sorted(set(l1["data_requirement_ids"] + ["DRQ034"]))
l1["evidence_source_ids"] = sorted(set(l1["evidence_source_ids"] + ["SRC077", "SRC078", "SRC070", "SRC075", "SRC076"]))
l1["reuse_search"] = "Read all 67 lookup types in DDA; none governs food allergens or the substances a pack is asked to flag. No other list in this model does."
MARKET = {"EU": "European Union", "GB": "United Kingdom"}
GENERIC: list[tuple[str, str, str]] = [
    ("SWEETENER", "Sweetener", "Food that holds a sweetener carries 'with sweetener(s)' next to its name, and 'with sugar(s) and sweetener(s)' where sugars are put in as well."),
    ("ASPARTAME", "Aspartame", "Food that holds aspartame or an aspartame-acesulfame salt says 'contains aspartame (a source of phenylalanine)' where it is named only by its E number, or 'contains a source of phenylalanine' where it is named."),
    ("POLYOLS", "Polyols over a tenth", "Food with more than 10% polyols put in says 'excessive consumption may produce laxative effects'."),
    ("LIQUORICE", "Liquorice", "Confectionery or drinks holding glycyrrhizinic acid or its ammonium salt at 100 mg/kg or 10 mg/l or more say 'contains liquorice', and at higher levels add a warning for people with high blood pressure."),
    ("CAFFEINE", "Caffeine", "Drinks above 150 mg/l say 'high caffeine content' and that they are not recommended for children or pregnant or breast-feeding women, with the caffeine in mg per 100 ml. Other food with caffeine put in for a physiological purpose says 'contains caffeine' with a similar warning and the amount."),
    ("PLANTSTEROL", "Plant sterols or stanols", "Food with plant sterols, sterol esters, stanols or stanol esters put in says so next to its name, gives the amount in its list of ingredients, and carries warnings for people who do not need to control cholesterol, people on cholesterol-lowering medicine, pregnant or breast-feeding women and children under five, and a limit of 3 g a day."),
    ("PROTECTIVEGAS", "Protective gas", "Food packaged in certain gases says 'packaged in a protective atmosphere'."),
    ("SUGARSPUTIN", "Sugars put in", "No statement of its own. It decides the 'with sugar(s) and sweetener(s)' statement and whether a pack may claim to have no sugars put in."),
]
new_vals: list[dict[str, Any]] = []
for pfx, mkt in MARKET.items():
    for code, name, text in GENERIC:
        new_vals.append({"code": f"{pfx}-{code}", "name": f"{name} ({pfx})", "definition": f"{mkt}. {text}", "parent_lookup": None, "parent_code": None})
new_vals += [
    {"code": "US-SUGARSPUTIN", "name": "Sugars put in (US)", "parent_lookup": None, "parent_code": None,
     "definition": "United States. Sugars put into the food during making or packaged as such, shown on their own line of the nutrition label. It also decides whether a pack may claim to have none."},
    {"code": "US-ASPARTAME", "name": "Aspartame (US)", "parent_lookup": None, "parent_code": None,
     "definition": "United States. Food that holds aspartame says 'Phenylketonurics: contains phenylalanine', in bold type on a contrasting background, on the principal display panel or the information panel."},
]
assert not {v["code"] for v in new_vals} & {v["code"] for v in l1["values"]}
l1["values"] += new_vals
l18 = LK["LKP018"]
l18["code"] = "ProductAllergensAndSubstancesPresenceTypes"
l18["definition"] = ("Whether a product contains an allergen or substance, because it is in what the product is made from, or only may be present through cross-contact. "
                     "You can rely on it to separate one the food is made with from one that could be present without being an ingredient. It is not the reason, which is the explanation held with the entry.")
for v in l18["values"]:
    if v["code"] == "CONTAINS":
        v["definition"] = "The allergen or substance is in the product by design, as an ingredient or in an ingredient, and is declared by what it is."
    if v["code"] == "MAY-CONTAIN":
        v["definition"] = "The allergen or substance is not an ingredient but could be present through cross-contact that cannot be avoided. The explanation held with it says how."
save("lookups", lks)

# ---------------------------------------------------------------- scope: terms and the assumption
scope: dict[str, Any] = load("scope")
terms: list[dict[str, Any]] = scope["terms"]
for t in terms:
    if t["id"] == "TRM016":
        t["meaning"] = ("In the United States, the sugars put into a food during making or packaged as such, within the total sugars. Sugars naturally in the food are not part of them. "
                        "Whether a product or ingredient has any is held as a substance, like an allergen, and how much is a nutrition value.")
        t["held_as"] = ["SBJ005", "LKP001", "LKP003", "SBJ006"]
        t["defined_by"] = ["REQ057", "REQ059"]
        t["data_requirements"] = ["DRQ009", "DRQ034"]
    if t["id"] == "TRM014":
        t["held_as"] = ["SBJ005", "LKP001", "LKP017", "LKP018"]
t25 = copy.deepcopy(next(t for t in terms if t["id"] == "TRM014"))
t25.update({"id": "TRM025", "term": "Flagged substance",
            "meaning": ("Something in a food, other than an allergen, whose presence a market asks the pack to flag, such as sugars put in, a sweetener, aspartame, polyols, liquorice, caffeine, plant sterols or a protective gas. "
                        "A product contains it or only may have it present, and the statement the pack carries follows from it."),
            "held_as": ["SBJ005", "LKP001", "LKP018"], "defined_by": ["REQ059", "REQ060", "REQ061"], "data_requirements": ["DRQ034"]})
terms.append(t25)
for a in scope["assumptions"]:
    if a["id"] == "SCA024":
        a["statement"] = ("Whether the sugars an ingredient brings count as put in, for a given finished product, is judged by the regulatory lead from the United States rule. "
                          "The same holds for whether a substance reaches the level that needs a statement, such as polyols above a tenth or caffeine above 150 mg/l. "
                          "The design holds the judgement as an entry for the substance on each product and ingredient, and the declared amount and how it was arrived at, and does not work any of them out.")
save("scope", scope)

# ---------------------------------------------------------------- test cases and summary
st: dict[str, Any] = load("state")
sc = st["scenarios"]
n49 = next(s for s in sc if s["id"] == "SCN049")
n49["question"] = "Does this product contain sugars put in, which of its ingredients bring them, and may its pack claim that it has none?"
n49["path"] = ["REL001", "SBJ005", "ATR034", "ATR093", "ATR035", "SBJ019", "SBJ008", "ATR048", "ATR051"]
sc.append({"id": "SCN050", "question": "Which statements must this pack carry because of what is in it?", "data_requirement_ids": ["DRQ034"],
           "kind": "designed", "as_at": "as-at", "path": ["REL001", "SBJ005", "ATR034", "ATR093", "SBJ019", "SBJ007", "ATR105", "ATR106"],
           "result": "pass", "reason": ""})
text = json.dumps(st)
st = json.loads(text.replace("ProductFoodBevAllergens,", "ProductFoodBevAllergensAndSubstances,"))
st["summary"] = sub(st["summary"], "and holds the authorisation it relies on where one is needed.",
                    "and holds the authorisation it relies on where one is needed. Allergens, and the other substances a market asks to be flagged, such as sugars put in or a sweetener, are held in one place for each product and ingredient, and the statement a pack must carry follows from them.")
save("state", st)
print("applied: allergens and substances")
