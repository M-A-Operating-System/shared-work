"""Resolves the second independent reading (15 December 2026): requirement -> data requirement -> model wording and structure.

Usage: python3 apply_reading2_1215.py <package-dir>
"""
from __future__ import annotations

import copy
import json
import re
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
KEPT: str = "This fact is kept in this one place for"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def by_id(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {i["id"]: i for i in items}


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"expected exactly one match for: {old[:80]!r} (found {text.count(old)})"
    return text.replace(old, new)


# ------------------------------------------------------------------ requirements
reqs: list[dict[str, Any]] = load("requirements")
R: dict[str, dict[str, Any]] = by_id(reqs)
R["REQ001"]["statement"] = ("A product is something the organisation sells, something it buys in order to make another product, or both. "
                            "A logical product only groups other products, and is neither.")
R["REQ009"]["statement"] = ("A change to the recipe of a product makes a different product only when both of these are true: the change alters something the pack must show, which is the list of ingredients, "
                            "an allergen statement or a declared nutrition value by more than the market's tolerance allows, and the business expects its customers or shoppers to tell the difference. "
                            "A small change that alters neither, such as a little less salt that stays within the tolerance, is the same product. "
                            "Where the recipes a product has in two markets differ, they are different products whether or not those two tests are met, because each market's pack declares its own recipe; "
                            "the two tests decide only changes made over time to the recipe of one product.")
R["REQ009"]["source_ids"] = ["SRC065", "SRC066", "SRC001", "SRC002", "SRC011"]
R["REQ054"]["statement"] = ("The items a pre-packed food must show on its pack are set for each market and are not the same in each. The European Union names twelve: the name of the food, the list of ingredients, "
                            "the allergens, the quantity of certain ingredients, the net quantity, a date mark, storage conditions or conditions of use, the name and address of the business, "
                            "the country of origin where required, instructions for use where the food is hard to use without them, the alcoholic strength of drinks above 1.2%, and a nutrition declaration. "
                            "The United Kingdom keeps the same regulation in its own law. The United States names, among others, the identity of the food, its ingredients, the business, the net quantity "
                            "and the nutrition facts, and requires a date mark only for infant formula.")
save("requirements", reqs)

# ------------------------------------------------------------------ lookups
lks: list[dict[str, Any]] = load("lookups")
L: dict[str, dict[str, Any]] = by_id(lks)
L["LKP004"]["definition"] = ("The items that a pre-packed food label must show, taken from the twelve the European Union names, from the items the United States names, and the batch number. "
                             "The list is open: an item is put on it when a market requires it or the business shows it on pack.")
for v in L["LKP004"]["values"]:
    if v["code"] == "BATCH":
        v["definition"] = "The batch or lot the food was made in. It is not one of the twelve the European Union names; it is kept because the business shows it on pack or a market's separate rules require it."
L["LKP004"]["values"] += [
    {"code": "INSTRUCTIONS", "name": "Instructions for use", "definition": "How to use the food, which the European Union requires where it would be hard to use properly without them.", "parent_code": None},
    {"code": "ALCOHOL", "name": "Alcoholic strength", "definition": "The alcohol content of a drink above 1.2% alcohol by volume, which the European Union requires.", "parent_code": None},
]
for v in L["LKP004"]["values"]:
    v.setdefault("parent_code", None)
L["LKP006"]["definition"] = sub(L["LKP006"]["definition"], "call the second and third kinds a health claim and a reduction of disease risk claim, and the United States calls them a structure/function claim and a health claim",
                                "call the third and fourth kinds a health claim and a reduction of disease risk claim, and the United States calls them a structure/function claim and a health claim")
L["LKP007"]["code"] = "ProductVariantsDifferenceTypes"
L["LKP007"]["definition"] = "What can differ between the variants of one logical product: their size, the kind of pack, or how many units the pack holds."
L["LKP018"]["definition"] = ("Whether a product contains an allergen, because the allergen is in what the product is made from, or only may be present through cross-contact. "
                             "You can rely on it to separate an allergen the food is made with from an allergen that could be present without being an ingredient. It is not the reason, which is the explanation held with the allergen.")
for v in L["LKP018"]["values"]:
    if v["code"] == "CONTAINS":
        v["definition"] = "The allergen is in the product by design, as an ingredient or in an ingredient, and is declared by the food it comes from."
sales: dict[str, Any] = next(x for x in lks if "Channel" in x["code"] and "Types" in x["code"])
sales["definition"] = sub(sales["definition"], "Every sales channel must name one.", "Each sales channel names one of these.")
save("lookups", lks)

# ------------------------------------------------------------------ data requirements
drqs: list[dict[str, Any]] = load("data-requirements")
D: dict[str, dict[str, Any]] = by_id(drqs)
D["DRQ001"]["prevent_how"][0] = "A product cannot be listed as an ingredient of itself, directly or through other products: the arrangement between a product and what it is made from is not allowed to loop back on itself."
D["DRQ006"]["must_record"] = ["Each size, format and pack count as its own product, linked to its logical product, with what makes it differ",
                              "Each change to a product, whether it made a different product or a new version of the same one",
                              "For each change, whether it altered the ingredient list, an allergen statement or a declared nutrition value beyond the market's tolerance, whether customers were expected to notice, and the reason"]
D["DRQ008"]["must_record"] = ["Each allergen an ingredient carries, named by the food it comes from and by the market whose list it belongs to",
                              "Each allergen a product declares in a market, and whether it is contained or only may be present"]
D["DRQ008"]["must_answer"] = ["Which allergens does each ingredient of this product carry, and does the product's declaration in each market include them?"]
D["DRQ008"]["prevent_how"] = ["The allergens a product declares are entered for each market. The design lists the allergens each of its ingredients carries, so an allergen that the declaration leaves off can be seen."]
D["DRQ009"]["must_record"][0] = "Each nutrition value shown on pack, the amount and unit it is stated for, the unit the value itself is stated in, how it was arrived at, and how far it may vary"
D["DRQ009"]["must_answer"][1] = "Which nutrients does the declaration of each market show?"
D["DRQ010"]["must_record"] = ["Each claim made, the market it is made in, the nutrient and condition it rests on, and what it is compared with where it compares: a named product, or a range of foods"]
D["DRQ023"]["prevent_how"] = ["Each market entry gives a country or a region, exactly one of the two (the rule is stated with the two facts in 5.7).",
                             "A product has one entry for each market and period."]
D["DRQ024"]["must_answer"] = ["Which of the fourteen United Kingdom allergens must this pack declare?"]
D["DRQ026"]["prevent_how"] = ["The arrangement between a product and its responsible business carries its dates and its country or region, so two businesses named for the same place at the same time can be seen as a conflict."]
D["DRQ032"]["must_record"] = ["For each product that groups variants, or is one, whether it is the grouping or the variant that can be sold"]
D["DRQ032"]["must_answer"] = ["Which of the products that have variants are the groupings, and which are the variants?"]
save("data-requirements", drqs)

# ------------------------------------------------------------------ subjects
sbj: list[dict[str, Any]] = load("subjects")
S: dict[str, dict[str, Any]] = by_id(sbj)
S["SBJ003"]["definition"] = sub(S["SBJ003"]["definition"],
                                "A recipe that differs from one market to another is not held as a version that applies in one market: the business decides whether each is a different product, and a different product has its own formulation.",
                                "A recipe that differs from one market to another is not held as a version that applies in one market: each is a different product, with its own formulation.")
S["SBJ005"]["definition"] = ("There is one of these for each allergen a product declares in a market, either because it contains the allergen or because the allergen may be present. "
                             "The allergen is a value from the list for that market, so a product sold in two markets has an entry for each. You can rely on it to say which allergens are declared, "
                             "whether each is contained or only may be present, how each came to be associated with the product, and whether it is known only because a supplier said so. "
                             "The entries are made by the business; the allergens each ingredient carries can be listed from the formulation, so an allergen left off can be seen. "
                             "It is not the production line or the factory that cross-contact arises in, which belong to the manufacturing model.")
S["SBJ007"]["definition"] = ("There is one of these for each item a pack prints, or must print, in a market, with whether the market requires it, such as the name of the food or the storage instructions. "
                             "You can rely on it for what the pack prints and the language it prints it in, kept as text apart from the facts it repeats, such as the allergens or the nutrition values, "
                             "so that a pack that disagrees with those facts can be seen. It is not the allergen or nutrition facts themselves, which are kept in their own concepts.")
S["SBJ008"]["definition"] = sub(S["SBJ008"]["definition"], "the condition it rests on, and the authorisation it relies on where one is needed.",
                                "the condition it rests on, what a comparison is made against, and the authorisation it relies on where one is needed.")
S["SBJ012"]["definition"] = sub(S["SBJ012"]["definition"], "and a different product is a product of its own.",
                                "and a different product that results is a product of its own. A change is recorded against the product as it was before the change.")
S["SBJ021"]["definition"] = sub(S["SBJ021"]["definition"], "It is not the artwork printed on the pack, which is kept as label items,", "It is not the wording printed on the pack, which is kept as label items,")
S["SBJ022"]["definition"] = ("There is one of these for each product that has a consumer goods fact to record, such as the name the law requires on its pack and how much its pack contains; a product of another industry has none. "
                             "You can rely on it for those facts and for whether the product is a Logical or a Local product, which is recorded only for a product that groups variants or is one. "
                             "It is not the product's own name and identity, which every industry shares, and it is not what the product is made from, its allergens or its labels, which are kept separately.")
save("subjects", sbj)

# ------------------------------------------------------------------ relationships
vbs: list[dict[str, Any]] = load("verbs")
V: dict[str, dict[str, Any]] = by_id(vbs)
V["REL001"]["definition"] = sub(V["REL001"]["definition"], "and the product's declared ingredient list, allergens and label follow from it.",
                                "and the product's declared ingredient list follows from it. A product cannot be an ingredient of itself, directly or through other products.")
V["REL004"]["definition"] = sub(V["REL004"]["definition"], "A claim measured against a range of foods has no such link and says so in its basis.",
                                "A claim measured against a range of foods has no such link, and the claim holds its basis.")
V["REL004"]["definition"] = sub(V["REL004"]["definition"], "What the claim is compared against and the difference between the two belong to the comparison and are kept here.",
                                "The difference between the two, where it is worked out, belongs to the comparison and is kept here.")
save("verbs", vbs)

# ------------------------------------------------------------------ roles
roles: list[dict[str, Any]] = load("roles")
RL: dict[str, dict[str, Any]] = by_id(roles)
contrast: dict[str, str] = {
    "ROL001": "It is separate from an Ingredient, which is defined by where a product goes and not by what goes into it.",
    "ROL002": "It is separate from a Made Product, which is defined by what goes into it.",
    "ROL003": "It is separate from a Logical Product, which groups variants and is never sold itself.",
    "ROL004": "It is separate from a Variant, which is one of the products a logical product groups and is sold on its own.",
    "ROL007": "It is separate from a Comparator, which is the product the claim is measured against.",
    "ROL008": "It is separate from a Claiming Product, which is the product whose pack makes the claim.",
    "ROL011": "It is separate from a Certifying Body, which grants a certification and does not hold it.",
    "ROL012": "It is separate from a Certification Holder, which holds the certification a Certifying Body grants.",
    "ROL013": "It is separate from a Responsible Business, which is the organisation the pack names and not the product.",
    "ROL014": "It is separate from a Labelled Product, which is the product whose pack names the business.",
}
for r in roles:
    d: str = r["definition"]
    d = re.sub(r" An? (product|organisation|document|location) can be both\.", "", d)
    d = re.sub(r" It is separate from [^.]*\.", "", d)
    if r["id"] in contrast:
        d = d.rstrip() + " " + contrast[r["id"]]
    r["definition"] = d
RL["ROL008"]["definition"] = sub(RL["ROL008"]["definition"], "no product is the Comparator and the comparison describes the range.", "no product is the Comparator and the claim holds the range as its basis.")
save("roles", roles)

# ------------------------------------------------------------------ attributes
attrs: list[dict[str, Any]] = load("attributes")
A: dict[str, dict[str, Any]] = by_id(attrs)
assert not any(i in A for i in ("ATR107", "ATR108"))
tmpl: dict[str, Any] = copy.deepcopy(A["ATR103"])


def new_attr(aid: str, code: str, definition: str, datatype: str, mandatory: bool, *, subject: str, drqs_: list[str], src: list[str]) -> dict[str, Any]:
    a: dict[str, Any] = copy.deepcopy(tmpl)
    a.update({"id": aid, "subject_id": subject, "relationship_id": None, "code": code, "definition": definition, "datatype": datatype, "lookup_id": None,
              "mandatory": mandatory, "critical": False, "reuse_search": "The parent is new to DDA, so it holds no attributes yet. No other attribute in this model holds this fact.",
              "data_requirement_ids": drqs_, "evidence_source_ids": src, "status": "active", "withdrawn_reason": None})
    return a


A["ATR003"]["definition"] = f"The version of the formulation this line belongs to, as kept on the product's formulation versions. {KEPT} a formulation line."
A["ATR008"]["status"] = "withdrawn"
A["ATR008"]["withdrawn_reason"] = "What a claim is compared against, including a range of foods that has no comparator product, is a fact about the claim, so it is held on the claim as ATR107."
A["ATR009"]["mandatory"] = False
A["ATR009"]["definition"] = ("The relative difference between the claiming product and a named comparator, as a percentage, worked out from their declared values. "
                             f"{KEPT} a comparison, and exists only where the claim is compared with a named product. It is worked out from the facts it names and is never typed in.")
attrs.append(new_attr("ATR107", "ProductClaimsComparisonBasis",
                      f"What a comparison claim is measured against: the named product, or the range of foods taken into account, such as the average of leading brands, and the category of foods the comparison is made within. {KEPT} a claim, and is given for a claim that compares.",
                      "TEXT", False, subject="SBJ008", drqs_=["DRQ010"], src=["SRC057", "SRC059"]))
attrs.append(new_attr("ATR108", "ProductNutritionValuesValueUnit",
                      f"The unit the declared value itself is stated in, such as kilojoules, kilocalories, grams, milligrams or micrograms, according to the nutrient and the market. {KEPT} a nutrition value.",
                      "TEXT", True, subject="SBJ006", drqs_=["DRQ009"], src=["SRC069", "SRC070"]))
A["ATR015"]["code"] = "ProductVariantsDifferenceType"
A["ATR015"]["definition"] = f"What makes the variant differ from the other variants of its logical product: its size, its format or its pack count. {KEPT} a variant."
A["ATR016"]["code"] = "ProductVariantsDifferenceValue"
A["ATR035"]["definition"] = ("Whether the allergen is carried into the product by one of its ingredients, worked out from the allergens its ingredients carry. "
                             "For example, a biscuit declares wheat and milk and its flour carries wheat, so wheat is from an ingredient and milk, which no ingredient carries, is not, and can be checked. "
                             f"{KEPT} a product's allergen. It is worked out from the facts it names and is never typed in.")
A["ATR063"]["definition"] = ("Whether the change made a different product, rather than a new version of what goes into the same one. A recipe change makes a different product only when it altered the list of ingredients, an allergen statement "
                             "or a declared nutrition value beyond the market's tolerance and customers were expected to notice; a change of net content, size, pack count or a certification mark that matters to the buyer always does. "
                             f"{KEPT} a change to a product.")
A["ATR079"]["definition"] = f"The region of the world the product is intended to be sold in, when the market is a region and not a single country. Exactly one of the region and the country is given. {KEPT} a market."
A["ATR080"]["definition"] = f"The country the product is intended to be sold in, when the market is a single country. Exactly one of the country and the region is given. {KEPT} a market."
A["ATR091"]["definition"] = f"The region the named business is responsible in, when the pack serves a region and not a single country. Exactly one of the region and the country is given. {KEPT} a responsible business."
A["ATR092"]["definition"] = f"The country the named business is responsible in, when the pack serves a single country. Exactly one of the country and the region is given. {KEPT} a responsible business."
A["ATR098"]["definition"] = ("Whether the product is a Logical product, a grouping of related sizes and packs that is never sold, or a Local product, a variant of a logical product that can be sold, chosen from a list. "
                             "It is recorded only for a product that groups variants or is one; a product with no variants is simply a product and has no kind. "
                             f"{KEPT} a product.")
A["ATR100"]["definition"] = ("Whether the change altered something the pack must show: the list of ingredients, an allergen statement or a declared nutrition value by more than the market's tolerance allows. "
                             f"It is the first of the two tests for a recipe change and is not the decision itself, which is recorded separately. {KEPT} a change to a product.")
save("attributes", attrs)
# the code of an attribute or list is the name the document shows, so rename it wherever it is cited
for fname in ("state", "derived", "baseline"):
    p: Path = PKG / f"{fname}.json"
    if p.exists():
        t: str = p.read_text()
        p.write_text(t.replace("ProductVariantsAxis", "ProductVariantsDifference"))

# the person responsible is the regulatory lead
for fname, key in (("attributes", "definition"), ("scope", None)):
    t = (PKG / f"{fname}.json").read_text()
    t = t.replace("judged by the person responsible for the claim,", "judged by the regulatory lead, who owns the labelling and claims rules,")
    t = t.replace("judged by the person responsible for the claim.", "judged by the regulatory lead.")
    t = t.replace("The person responsible for the claim judges it", "The regulatory lead judges it")
    t = t.replace("as the person responsible reads", "as the regulatory lead reads")
    t = t.replace("stated by the person responsible from", "stated by the regulatory lead from")
    t = t.replace("judged by the person responsible from", "judged by the regulatory lead from")
    (PKG / f"{fname}.json").write_text(t)

# ------------------------------------------------------------------ scope and summary
scope: dict[str, Any] = load("scope")
SC: dict[str, dict[str, Any]] = {i["id"]: i for k in ("in_scope", "out_of_scope", "assumptions", "questions_unanswered") for i in scope[k]}
SC["SCI011"]["statement"] = ("The markets covered: the United States, the European Union and the United Kingdom, and for each the allergens a product must name, the language of its pack and who is named on it as responsible")
SC["SCI012"]["statement"] = ("The products and ingredients that make up each product, to any depth. Other models, including CPG Manufacturing and Supply Chain, refer to them and do not hold their own")
SC["SCI013"]["statement"] = ("The kinds of claim a pack can make (nutrition content, comparison, health, reduction of disease risk and absence of a substance) and the authorisation a health claim relies on")
n_i: int = max(int(i["id"][3:]) for i in scope["in_scope"])
scope["in_scope"] += [
    {"id": f"SCI{n_i + 1:03d}", "statement": "The certifications a product holds, who granted each and for how long"},
    {"id": f"SCI{n_i + 2:03d}", "statement": "Which ingredients may stand in for which, under what conditions, and what a swap does to the label"},
    {"id": f"SCI{n_i + 3:03d}", "statement": "Each change that makes a product a different product, or only a new version of its formulation, with the reason for the decision"},
    {"id": f"SCI{n_i + 4:03d}", "statement": "Whether an ingredient was assessed for fraud, and when"},
]
SC["SCO013"]["statement"] = sub(SC["SCO013"]["statement"], "but none is included here by choice.", "but none is included in this design.")
SC["SCQ005"]["note"] = sub(SC["SCQ005"]["note"], ", now that Northern Ireland is held within the United Kingdom ", " ")
SC["SCA022"]["statement"] = sub(SC["SCA022"]["statement"], "Where a recipe differs by market, each recipe belongs to its own product, so the product a batch refers to settles which recipe it was made to.",
                                "Where a recipe differs by market, each recipe belongs to its own product (requirement REQ009), so the product a batch refers to settles which recipe it was made to.")
n_a: int = max(int(i["id"][3:]) for i in scope["assumptions"]) + 1
scope["assumptions"].append({"id": f"SCA{n_a:03d}", "statement": "That a recipe which differs between two markets makes two products is this design's reading of the identity rules, which say a product is distinguished when declared information differs and customers are expected to notice. The sources do not address markets, and the regulatory lead is asked to confirm it."})
save("scope", scope)

state: dict[str, Any] = load("state")
state["summary"] = (
    "This design covers what a food or beverage product is, what goes into it, where it is sold, what it must be, how long it lasts, who may supply its ingredients and what may be said about it on pack.\n\n"
    "The formulation, also called the recipe, is the list of what goes into a product and how much, and is at the heart of the design. Because every product records what it is made from, a change to an ingredient shows which products use it. "
    "A claim that names a nutrient is linked to that nutrient, so a change to the nutrient shows which claims are about it. Which labels and other claims are affected remains a judgement for the regulatory lead. "
    "Where an ingredient is bought in already made, the design relies on what the supplier declares is inside it, and records who declared it and whether it was checked.\n\n"
    "Products are held in two layers. Each size, format and pack count is a product in its own right, with its own identifiers, formulation, allergens and label. A logical product above them groups the variants that belong together and is never made, bought or sold itself. "
    "It exists only where there are variants to group, and a product with no variants is simply a product. Product is used by every industry, so the facts only a consumer goods product has sit in its consumer goods definition, "
    "which says whether a product that has variants is the logical product or a local one, a variant that can be sold. Whether a product is an ingredient is identified from the formulations it appears in.\n\n"
    "A change to a recipe makes a different product only where it alters the list of ingredients, an allergen statement or a declared nutrition value beyond the tolerance the market allows, and the business expects its customers to notice. "
    "Any other recipe change is a new formulation version of the same product. A change of net content, size, pack count or a certification mark that matters to the buyer always makes a different product, and so does a recipe that differs between two markets.\n\n"
    "A product is listed in markets, each named by a country or by a wider region, and the items on its pack, the claims it makes and the sales channels it uses belong to that listing. "
    "A claim is a nutrition claim, a comparison, a health claim, a claim of lower disease risk or a claim that a substance is absent, and holds the authorisation it relies on where one is needed. "
    "The design covers three markets, the United States, the European Union and the United Kingdom, which includes Northern Ireland, and no others. It holds a market as a value in its lists, so it extends to any other country or wider region without a change of structure.\n\n"
    "The design has these limits. It cannot say what is inside a bought-in ingredient beyond what the supplier declares. It finds every product that uses a recalled ingredient but not which batches. "
    "It does not work a product's shelf life out from the shelf lives of its ingredients, because the rule depends on processing, which the sources do not describe. "
    "It holds the authorisation a health claim relies on and does not check it against a register. It treats the European Union as one market and does not map its member countries, "
    "and it treats the United Kingdom as one market with no entry of its own for Northern Ireland (assumptions SCA012 and SCA014). "
    "Batches, factories and the places inside them down to the shop floor, supplier sites and supply chain detail belong to the proposed CPG Manufacturing and Supply Chain model.")
for s_ in state["scenarios"]:
    if s_["id"] == "SCN010":
        s_["path"] = ["REL004", "SBJ008", "ATR107", "ATR009"]
    if s_["id"] == "SCN022":
        s_["question"] = "A supplier changes what is inside an ingredient. Which of our labels does that reach?"
save("state", state)

sc_m: dict[str, Any] = load("scope")
sc_m["model"]["description"] = sub(sc_m["model"]["description"],
                                   "Which labels and claims a change to a recipe reaches and which suppliers may supply an ingredient on a given date are worked out from these arrangements and not kept as facts of their own.",
                                   "Which products use a changed ingredient, which claims are about a changed nutrient, and which suppliers may supply an ingredient on a given date are worked out from these arrangements and not kept as facts of their own.")
sc_m["model"]["description"] = sub(sc_m["model"]["description"], "whether it is a Logical or a Local product,", "whether a product that has variants is a Logical or a Local product,") \
    if "whether it is a Logical or a Local product," in sc_m["model"]["description"] else sc_m["model"]["description"]
save("scope", sc_m)

# ------------------------------------------------------------------ source description
srcs: list[dict[str, Any]] = load("sources")
for s_ in srcs:
    if s_["id"] == "SRC072":
        s_["why_included"] = "That a date mark is required in the United States only for infant formula, so the items a pack must show differ by market."
save("sources", srcs)
print("applied: reading 2 JSON fixes, new assumption", f"SCA{n_a:03d}")
