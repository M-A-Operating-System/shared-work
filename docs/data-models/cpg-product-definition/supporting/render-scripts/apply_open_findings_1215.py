"""Resolve the open findings of the independent reading through sources -> business requirements ->
data requirements -> model (15 December 2026): F03, F04, F05, F10, F11, F12, F14, F15.

Usage: python3 apply_open_findings_1215.py <package-dir>
"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, (old, text[:100])
    return text.replace(old, new)


def by_id(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {i["id"]: i for i in items}


KEPT: str = "This fact is kept in this one place for"

# ------------------------------------------------------------------ sources
sources: list[dict[str, Any]] = load("sources")
have: set[str] = {s["id"] for s in sources}
NEW: list[tuple[str, str, str, str, str, str]] = [
    ("SRC069", "Regulation (EU) No 1169/2011, Articles 30 to 33: the nutrition declaration", "European Union and United Kingdom (retained law)",
     "https://www.legislation.gov.uk/eur/2011/1169/chapter/IV/section/3/data.html",
     "The nutrition declaration must show the energy value and the amounts of fat, saturates, carbohydrate, sugars, protein and salt. It may be supplemented with mono-unsaturates, polyunsaturates, polyols, starch, fibre and certain vitamins and minerals. Values are expressed per 100 g or per 100 ml, and may also be given per portion.",
     "The nutrients and the quantity they are stated for in the European Union and the United Kingdom."),
    ("SRC070", "21 CFR 101.9: nutrition labeling of food", "United States",
     "https://www.law.cornell.edu/cfr/text/21/101.9",
     "The Nutrition Facts label must show calories, total fat, saturated fat, trans fat, cholesterol, sodium, total carbohydrate, dietary fibre, total sugars, added sugars, protein, vitamin D, calcium, iron and potassium, per serving. Other nutrients are voluntary, and per 100 g or 100 ml is an optional extra column.",
     "The nutrients and the quantity they are stated for in the United States."),
    ("SRC071", "21 CFR Part 101, Subpart A: general provisions of food labeling", "United States",
     "https://www.law.cornell.edu/cfr/text/21/part-101/subpart-A",
     "Names the label statements the United States requires on a packaged food: identity of the food (101.3), designation of ingredients (101.4), name and place of business (101.5), net quantity of contents (101.7) and nutrition labeling (101.9).",
     "The items a pack must show in the United States."),
    ("SRC072", "Working with the food industry to reduce confusion over date labels", "United States Food and Drug Administration",
     "https://www.fda.gov/news-events/fda-voices-perspectives-fda-leadership-and-experts/working-food-industry-reduce-confusion-over-date-labels/",
     "Date labels are not required by federal regulations, with one exception: infant formula must carry a use-by date.",
     "That a date mark is not among the items the United States requires on a pack, so the items differ by market."),
    ("SRC073", "Commission Implementing Regulation (EU) No 828/2014: requirements for the provision of information on the absence or reduced presence of gluten in food", "European Union and United Kingdom (retained law)",
     "https://www.legislation.gov.uk/eur/2014/828/data.html",
     "A food may be described as gluten-free only if it contains no more than 20 mg/kg of gluten as sold to the final consumer, and as very low gluten at no more than 100 mg/kg.",
     "The condition an absence claim rests on in the European Union and the United Kingdom."),
    ("SRC074", "Questions and answers: gluten-free food labeling final rule", "United States Food and Drug Administration",
     "https://www.fda.gov/food/allergens/questions-and-answers-gluten-free-food-labeling-final-rule",
     "A gluten-free claim must meet 21 CFR 101.91: the food contains no gluten-containing grain, or nothing derived from one that has not been processed to remove gluten, and any unavoidable gluten is under 20 ppm. The claim is voluntary.",
     "The condition an absence claim rests on in the United States."),
]
for sid, title, org, url, establishes, why in NEW:
    assert sid not in have
    sources.append({"id": sid, "title": title, "organisation": org, "url": url, "retrieved": "2026-12-15", "scope_ids": ["SCI011"],
                    "type": "regulatory", "establishes": establishes, "why_included": why, "status": "active", "withdrawn_reason": None, "applies": None})
types: set[str] = {s.get("type") for s in sources}
save("sources", sources)

# ------------------------------------------------------------------ business requirements
reqs: list[dict[str, Any]] = load("requirements")
R: dict[str, dict[str, Any]] = by_id(reqs)
R["REQ018"]["statement"] = ("A claim that compares a product with others states the difference, and the comparison is made with foods of the same category, "
                            "taking account of a range of foods of that category. The comparison may be with one named product or with a range of foods.")
R["REQ031"]["statement"] = "A supplier states properties of what it has supplied, and the organisation may or may not check each statement."
R["REQ048"]["statement"] = ("In law a claim is one of three kinds: about the nutrition of the food, about a relationship between the food and health, or about reducing the risk of a disease. "
                            "Two more kinds are kept apart because each has conditions of its own: a comparison with another food, which must state the difference, "
                            "and a statement that the food is free of a substance, which must meet a stated limit. The kind decides what the claim must meet.")
R["REQ048"]["source_ids"] = sorted(set(R["REQ048"]["source_ids"]) | {"SRC073", "SRC074"})
NEWREQ: list[tuple[str, str, str, list[str]]] = [
    ("REQ054", "The items a pre-packed food must show on its pack are set for each market and are not the same in each. The European Union names twelve, including a date mark, storage conditions and a nutrition declaration. The United States names, among others, the identity of the food, its ingredients, the business, the net quantity and the nutrition facts, and requires a date mark only for infant formula.",
     ["SRC046", "SRC071", "SRC072"]),
    ("REQ055", "The nutrients a nutrition declaration must show, and the quantity they are stated for, differ by market. The European Union and the United Kingdom require energy, fat, saturates, carbohydrate, sugars, protein and salt, per 100 g or 100 ml, and allow others. The United States requires calories, total and saturated fat, trans fat, cholesterol, sodium, total carbohydrate, fibre, total sugars and the sugars put in during making, protein, vitamin D, calcium, iron and potassium, per serving.",
     ["SRC069", "SRC070", "SRC005"]),
    ("REQ056", "A claim that a food is free of a substance may be made only where the food meets the limit the market sets. For gluten the limit is no more than 20 mg/kg of gluten in the European Union, the United Kingdom and the United States.",
     ["SRC073", "SRC074"]),
]
for rid, text, srcs in NEWREQ:
    assert rid not in R
    reqs.append({"id": rid, "category": "Declaration", "owner": "Regulatory lead", "subgroup_id": None, "satisfied_by": "model", "status": "active",
                 "withdrawn_reason": None, "statement": text, "source_ids": srcs})
save("requirements", reqs)

# ------------------------------------------------------------------ data requirements
drqs: list[dict[str, Any]] = load("data-requirements")
D: dict[str, dict[str, Any]] = by_id(drqs)
D["DRQ007"]["business_requirement_ids"] = ["REQ012", "REQ020", "REQ041", "REQ042", "REQ054"]
D["DRQ007"]["must_record"] = ["Every item that a market requires, or a product carries, on the pack for a product in that market, whether the market requires it, the provision it comes from, and what the pack says"] + D["DRQ007"]["must_record"][1:]
D["DRQ007"]["must_answer"] = ["What does each market require this pack to show, is everything it requires present, and what does each item say?"]
D["DRQ009"]["business_requirement_ids"] = ["REQ014", "REQ015", "REQ016", "REQ055"]
D["DRQ009"]["must_record"] = ["Each nutrition value shown on pack, the amount and unit it is stated for, how it was arrived at, and how far it may vary"] + D["DRQ009"]["must_record"][1:]
D["DRQ009"]["must_answer"] = D["DRQ009"]["must_answer"] + ["Which nutrients must this market's declaration show?"]
D["DRQ010"]["business_requirement_ids"] = D["DRQ010"]["business_requirement_ids"] + ["REQ056"]
D["DRQ033"]["business_requirement_ids"] = D["DRQ033"]["business_requirement_ids"] + ["REQ056"]
D["DRQ033"]["must_record"][0] = "The kind of each claim: nutrition content, comparison, health, reduction of disease risk or absence of a substance"
D["DRQ012"]["must_record"] = ["What a supplier's document says about what it supplied, who issued it and when, and for each statement whether the organisation checked it"]
D["DRQ012"]["must_prevent"] = ["A supplier's statement shown as though the organisation had checked it"]
D["DRQ012"]["prevent_how"] = ["Every statement a supplier makes must say whether the organisation checked it."]
D["DRQ012"]["prevent_resolution"] = [{"must_prevent_index": 0, "expressed_by": "mandatory-attribute", "artefact_id": "ATR102"}]
save("data-requirements", drqs)

# ------------------------------------------------------------------ lookups
lks: list[dict[str, Any]] = load("lookups")
L: dict[str, dict[str, Any]] = by_id(lks)
L["LKP003"]["definition"] = ("The nutrients and energy that the nutrition declaration of the three markets must show. For the European Union and the United Kingdom: energy, fat, saturates, carbohydrate, sugars, protein and salt. "
                             "For the United States: calories, total and saturated fat, trans fat, cholesterol, sodium, total carbohydrate, fibre, total sugars and the sugars put in during making, protein, vitamin D, calcium, iron and potassium. "
                             "A nutrient outside these becomes a value of this list when a market requires it or the business chooses to show it.")
for v in L["LKP003"]["values"]:
    if v["code"] == "ENERGY":
        v["definition"] = "The energy value of the food, shown as calories in the United States."
    if v["code"] == "SALT":
        v["definition"] = "Salt, which the European Union and the United Kingdom declare in place of sodium."
    if v["code"] == "FAT":
        v["definition"] = "Total fat."
    if v["code"] == "SUGARS":
        v["definition"] = "Sugars within the carbohydrate, shown as total sugars in the United States."
L["LKP003"]["values"] += [
    {"code": "TRANSFAT", "name": "Trans fat", "definition": "Trans fatty acids within the fat, which the United States requires."},
    {"code": "CHOLESTEROL", "name": "Cholesterol", "definition": "Cholesterol, which the United States requires."},
    {"code": "SODIUM", "name": "Sodium", "definition": "Sodium, which the United States declares in place of salt."},
    {"code": "FIBRE", "name": "Fibre", "definition": "Dietary fibre within the carbohydrate, which the United States requires and the European Union allows."},
    {"code": "ADDEDSUGARS", "name": "Sugars put in", "definition": "The sugars put into the food during making, within the total sugars, which the United States requires."},
    {"code": "VITAMIND", "name": "Vitamin D", "definition": "Vitamin D, which the United States requires."},
    {"code": "CALCIUM", "name": "Calcium", "definition": "Calcium, which the United States requires."},
    {"code": "IRON", "name": "Iron", "definition": "Iron, which the United States requires."},
    {"code": "POTASSIUM", "name": "Potassium", "definition": "Potassium, which the United States requires."},
]
L["LKP003"]["evidence_source_ids"] = ["SRC005", "SRC069", "SRC070"]
LK4: dict[str, str] = {
    "DATEMARK": "The use-by or best-before date. The European Union and the United Kingdom require it, and the United States requires it only for infant formula.",
    "STORAGE": "How to store and use the food, which the European Union requires where the food needs special conditions.",
    "NUTRITION": "Energy and the main nutrients, in the form each market sets.",
    "ORIGIN": "Where the food, or its main ingredient, comes from, where the market requires it.",
    "BATCH": "The batch or lot the food was made in, which some markets require.",
}
for v in L["LKP004"]["values"]:
    if v["code"] in LK4:
        v["definition"] = LK4[v["code"]]
L["LKP004"]["evidence_source_ids"] = ["SRC006", "SRC007", "SRC046", "SRC071"]
k6: dict[str, Any] = L["LKP006"]
k6["definition"] = sub(k6["definition"], "The four kinds of claim a pack can make, which decide the conditions it must meet: a claim about what the food contains, a claim that compares it with another product, a claim of a relationship to health, and a claim of a lower risk of disease.",
                       "The five kinds of claim a pack can make, which decide the conditions it must meet: a claim about what the food contains, a claim that compares it with other foods, a claim of a relationship to health, a claim of a lower risk of disease, and a claim that the food is free of a substance.")
for v in k6["values"]:
    if v["code"] == "COMPARATIVE":
        v["definition"] = "Rests on a stated difference against one named product or a range of foods of the same category."
k6["values"].append({"code": "ABSENCE", "name": "Absence claim", "definition": "Says the food is free of a substance, or has less than a stated limit of it, such as gluten free. It rests on the limit the market sets, which is 20 mg/kg of gluten for a gluten-free claim."})
k6["evidence_source_ids"] = k6["evidence_source_ids"] + ["SRC073", "SRC074"]
save("lookups", lks)

# ------------------------------------------------------------------ attributes
attrs: list[dict[str, Any]] = load("attributes")
A: dict[str, dict[str, Any]] = by_id(attrs)
assert not any(i in A for i in ("ATR102", "ATR103", "ATR104", "ATR105", "ATR106", "ATR107", "ATR108", "ATR109", "ATR110", "ATR111"))
A["ATR001"]["definition"] = f"How much of the ingredient or packaging item is used to make one of the product, in the unit given beside it, as measured at the time of use. {KEPT} a formulation line."
A["ATR004"]["definition"] = (f"Where a food ingredient falls in the declared list for the product, heaviest first. A packaging item has no place in the list. {KEPT} a formulation line. "
                             "It is worked out from the quantities used where they are weights, and stated by the organisation where they are not.")
A["ATR004"]["mandatory"] = False
A["ATR004"]["critical"] = False
A["ATR004"]["nature"] = "observed"
A["ATR004"]["derived_from"] = []
A["ATR008"]["definition"] = (f"What the claim is compared against: the named product, or the range of foods taken into account, such as the average of leading brands. "
                             f"The basis also says the category of foods the comparison is made within. {KEPT} a comparison.")
A["ATR048"]["definition"] = sub(A["ATR048"]["definition"], "What kind of claim this is: a content claim, a comparison, a health claim or a reduction of disease risk claim.",
                                "What kind of claim this is: a content claim, a comparison, a health claim, a reduction of disease risk claim or an absence claim.")
A["ATR048"]["evidence_source_ids"] = A["ATR048"]["evidence_source_ids"] + ["SRC073", "SRC074"]
A["ATR038"]["definition"] = f"The declared value, for the amount and unit stated beside it, in the unit for that nutrient. {KEPT} a nutrition value."
A["ATR038"]["evidence_source_ids"] = ["SRC005", "SRC069", "SRC070"]
A["ATR037"]["evidence_source_ids"] = A["ATR037"]["evidence_source_ids"] + ["SRC069", "SRC070"] if "evidence_source_ids" in A["ATR037"] else ["SRC069", "SRC070"]
A["ATR014"]["status"] = "withdrawn"
A["ATR014"]["withdrawn_reason"] = "Whether the organisation checked a statement is a fact about each statement, not about the document as a whole, so it is held on the statement as ATR102."
tmpl: dict[str, Any] = copy.deepcopy(A["ATR081"])


def new_attr(aid: str, code: str, definition: str, datatype: str, mandatory: bool, critical: bool, *, subject: str, lookup: str | None = None,
             drqs_: list[str], src: list[str], classification: str = "PUBLIC", nature: str = "observed") -> dict[str, Any]:
    a: dict[str, Any] = copy.deepcopy(tmpl)
    a.update({"id": aid, "subject_id": subject, "relationship_id": None, "code": code, "definition": definition, "datatype": datatype, "lookup_id": lookup,
              "nature": nature, "derived_from": [], "mandatory": mandatory, "critical": critical, "classification": classification,
              "reuse_search": "The parent is new to DDA, so it holds no attributes yet. No other attribute in this model holds this fact.",
              "data_requirement_ids": drqs_, "evidence_source_ids": src, "status": "active", "withdrawn_reason": None})
    return a


attrs.append(new_attr("ATR102", "DocumentDeclarationsVerified",
                      f"Whether the organisation checked this statement, or took it on the supplier's word. {KEPT} a document's statement.",
                      "BOOLEAN", True, True, subject="SBJ017", drqs_=["DRQ012"], src=["SRC026", "SRC019", "SRC063"], classification="INTERNAL"))
attrs.append(new_attr("ATR103", "ProductNutritionValuesReferenceAmount",
                      f"The amount of food the value is stated for, such as 100 or 55. {KEPT} a nutrition value.",
                      "FLOAT", True, True, subject="SBJ006", drqs_=["DRQ009"], src=["SRC069", "SRC070"]))
attrs.append(new_attr("ATR104", "ProductNutritionValuesReferenceUnit",
                      f"The unit the reference amount is measured in, such as grams or millilitres. {KEPT} a nutrition value.",
                      "LOOKUP", True, False, subject="SBJ006", lookup="LKP009", drqs_=["DRQ009"], src=["SRC069", "SRC070"]))
A["ATR047"]["mandatory"] = False
A["ATR047"]["definition"] = f"What the pack prints for this item, exactly as printed. It is empty where the market requires the item and the pack does not yet print it. {KEPT} a label item."
attrs.append(new_attr("ATR105", "ProductLabelItemsRequired",
                      f"Whether the market requires this item on the pack of this product, as the person responsible reads the market's published rules. {KEPT} a label item.",
                      "BOOLEAN", True, True, subject="SBJ007", drqs_=["DRQ007"], src=["SRC046", "SRC071", "SRC072"]))
attrs.append(new_attr("ATR106", "ProductLabelItemsProvision",
                      f"The article or section of the market's law that requires the item, where it is required. {KEPT} a label item.",
                      "TEXT", False, False, subject="SBJ007", drqs_=["DRQ007"], src=["SRC046", "SRC071", "SRC072"]))
save("attributes", attrs)

# ------------------------------------------------------------------ subjects
subs: list[dict[str, Any]] = load("subjects")
S: dict[str, dict[str, Any]] = by_id(subs)
S["SBJ003"]["definition"] = ("There is one of these for each version of a product's formulation, with the date it applies from. You can rely on it to say which version of what goes into a product is in force, so that every ingredient line belongs to exactly one version. "
                             "A recipe that differs from one market to another is not held as a version that applies in one market: the business decides whether each is a different product, and a different product has its own formulation. "
                             "It is not the ingredient lines themselves, which are the relationship between a product and what it is made from.")
S["SBJ017"]["definition"] = ("There is one of these for each property a document states about a product or ingredient. You can rely on it for what the document says, one property at a time, and for whether the organisation checked that statement or took it on the supplier's word. "
                             "It is not who issued the document or which product it is about, which come from the document's relationships.")
S["SBJ006"]["evidence_source_ids"] = S["SBJ006"]["evidence_source_ids"] + ["SRC069", "SRC070"]
S["SBJ007"]["definition"] = sub(S["SBJ007"]["definition"], "There is one of these for each item a pack must print in a market,",
                                "There is one of these for each item a pack prints, or must print, in a market, with whether the market requires it,")
S["SBJ007"]["evidence_source_ids"] = S["SBJ007"]["evidence_source_ids"] + ["SRC046", "SRC071", "SRC072"]
save("subjects", subs)

# ------------------------------------------------------------------ roles and relationships
roles: list[dict[str, Any]] = load("roles")
RL: dict[str, dict[str, Any]] = by_id(roles)
BOTH: dict[str, str] = {"ROL010": "An organisation", "ROL012": "An organisation", "ROL014": "An organisation", "ROL018": "An organisation",
                        "ROL016": "A document", "ROL017": "A document"}
for r in roles:
    if r["status"] != "active":
        continue
    sentences: list[str] = re.split(r"(?<=\.) ", r["definition"])
    if re.search(r"stops being|stays an Issued", sentences[-1]):
        sentences = sentences[:-1]
    text: str = " ".join(sentences)
    m = re.search(r"It is not (an? [A-Z][A-Za-z ]+?), which ([^.]+)\.", text)
    if m:
        who: str = BOTH.get(r["id"], "A product")
        text = text.replace(m.group(0), f"It is separate from {m.group(1)}, which {m.group(2)}. {who} can be both.")
    r["definition"] = text
RL["ROL008"]["definition"] = ("A product is a Comparator while it is named as the reference in a comparison on another product's pack. It is the product the claim is measured against. "
                              "Where the claim is measured against a range of foods, such as an average of leading brands, no product is the Comparator and the comparison describes the range. "
                              "It is separate from an Ingredient, which goes into another product and is not measured against. A product can be both.")
save("roles", roles)
verbs: list[dict[str, Any]] = load("verbs")
VB: dict[str, dict[str, Any]] = by_id(verbs)
VB["REL004"]["definition"] = sub(VB["REL004"]["definition"], "While it holds, the other product, or an average of leading brands, is the reference the claim is measured against.",
                                 "While it holds, the other product is the reference the claim is measured against. A claim measured against a range of foods has no such link and says so in its basis.")
VB["REL008"]["definition"] = sub(VB["REL008"]["definition"], "Whether the organisation checked what the document states belongs to the arrangement and is kept here. It carries no start and end dates of its own.",
                                 "Whether the organisation checked each statement is kept with the statement. It carries no start and end dates of its own.")
VB["REL008"]["evidence_source_ids"] = VB["REL008"]["evidence_source_ids"]
save("verbs", verbs)

# ------------------------------------------------------------------ scope
scope: dict[str, Any] = load("scope")
for a in scope["in_scope"]:
    if a["id"] == "SCI013":
        a["statement"] = "The kinds of claim a pack can make, nutrition content, comparison, health, reduction of disease risk and absence of a substance, and the authorisation a health claim relies on"
for a in scope["assumptions"]:
    if a["id"] == "SCA022":
        a["statement"] = sub(a["statement"], "Where a product's formulation differs by market, the batch does not say which market's version it was made to.",
                             "Where a recipe differs by market, each recipe belongs to its own product, so the product a batch refers to settles which recipe it was made to.")
    if a["id"] == "SCA017":
        a["statement"] = a["statement"] + " The same holds for a claim that a food is free of a substance, which is judged against the allergens and ingredients of the product."
scope["assumptions"].append({"id": "SCA023", "statement": "Which items a market requires on the pack of a product is stated by the person responsible from the published rules, and the design records that answer for each product and market. It does not evaluate the rules or judge whether what a pack prints is correct."})
save("scope", scope)

# ------------------------------------------------------------------ state: scenarios
state: dict[str, Any] = load("state")
for s in state["scenarios"]:
    s["path"] = ["ATR102" if p == "ATR014" else p for p in s["path"]]
    if s["id"] == "SCN012":
        s["path"] = ["ATR102", "SBJ004", "SBJ017", "REL009", "ATR065"]
    if s["id"] == "SCN021":
        s["path"] = ["REL005", "REL008", "SBJ017", "ATR102"]
    if s["id"] == "SCN007":
        s["question"] = "What does each market require this pack to show, is everything it requires present, and what does each item say?"
        s["path"] = ["SBJ019", "SBJ007", "ATR045", "ATR105", "ATR047"]
n: int = max(int(s["id"][3:]) for s in state["scenarios"]) + 1
state["scenarios"] += [
    {"id": f"SCN{n:03d}", "question": "Which nutrients must this market's declaration show, and what amount is each value stated for?", "data_requirement_ids": ["DRQ009"], "kind": "designed",
     "as_at": "as-at", "path": ["SBJ006", "ATR037", "ATR038", "ATR103", "ATR104"], "result": "pass", "reason": ""},
    {"id": f"SCN{n + 1:03d}", "question": "Which claims say a product is free of something, and what does each rest on?", "data_requirement_ids": ["DRQ033"], "kind": "designed",
     "as_at": "as-at", "path": ["SBJ019", "SBJ008", "ATR048", "ATR050", "ATR051"], "result": "pass", "reason": ""},
]
state["summary"] = state["summary"]
save("state", state)
print("applied; scenarios", f"SCN{n:03d}", f"SCN{n + 1:03d}", "| source types in use:", sorted(t for t in types if t))
