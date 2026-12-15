"""Resolves the fourth independent reading and adds the terms table (15 December 2026).

Order: JSON first (requirements, data requirements, model, scope, terms), then the document wording.

Usage: python3 apply_reading4_1215.py <package-dir>
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
HERE: Path = Path(__file__).resolve().parent
KEPT: str = "This fact is kept in this one place for"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def by_id(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {i["id"]: i for i in items}


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"expected exactly one match for: {old[:90]!r} (found {text.count(old)})"
    return text.replace(old, new)


# ------------------------------------------------------------------ requirements
reqs: list[dict[str, Any]] = load("requirements")
R: dict[str, dict[str, Any]] = by_id(reqs)
R["REQ058"]["statement"] += " This is the design's own reading of the identity rules, and confirmation is asked in SCQ006."
save("requirements", reqs)

# ------------------------------------------------------------------ data requirements
drqs: list[dict[str, Any]] = load("data-requirements")
D: dict[str, dict[str, Any]] = by_id(drqs)
D["DRQ032"]["temporality"] = "current"
D["DRQ009"]["must_record"].append("The market a declaration is made for, where a value is stated for a market")
save("data-requirements", drqs)

# ------------------------------------------------------------------ subjects
sbj: list[dict[str, Any]] = load("subjects")
S: dict[str, dict[str, Any]] = by_id(sbj)
S["SBJ005"]["definition"] = sub(S["SBJ005"]["definition"], "The entries are made by the business;",
                                "For an ingredient, the entries state which allergens it carries, using the market list that applies to the product it goes into. The entries are made by the business;")
S["SBJ006"]["definition"] = S["SBJ006"]["definition"].rstrip() + " Where a value is declared for a market, it names the market and the amount it is stated for, so the same nutrient can be held once per market."
save("subjects", sbj)

# ------------------------------------------------------------------ attributes
attrs: list[dict[str, Any]] = load("attributes")
A: dict[str, dict[str, Any]] = by_id(attrs)
assert not any(i in A for i in ("ATR109", "ATR117"))
tmpl: dict[str, Any] = copy.deepcopy(A["ATR081"])


def new_attr(aid: str, code: str, definition: str, datatype: str, mandatory: bool, *, subject: str, drq: str, like: str) -> dict[str, Any]:
    a: dict[str, Any] = copy.deepcopy(tmpl)
    a.update({"id": aid, "subject_id": subject, "relationship_id": None, "code": code, "definition": definition, "datatype": datatype, "lookup_id": None,
              "mandatory": mandatory, "critical": False, "temporality": "as-at",
              "reuse_search": "The parent is new to DDA, so it holds no attributes yet. No other attribute in this model holds this fact.",
              "data_requirement_ids": [drq], "evidence_source_ids": list(A[like]["evidence_source_ids"]), "status": "active", "withdrawn_reason": None})
    return a


n: int = 109
for subj, base, drq, like, what in (("SBJ005", "ProductAllergens", "DRQ008", "ATR093", "allergen entry"),
                                    ("SBJ006", "ProductNutritionValues", "DRQ009", "ATR039", "nutrition value"),
                                    ("SBJ009", "ProductShelfLives", "DRQ013", "ATR055", "shelf life"),
                                    ("SBJ010", "ProductOrigins", "DRQ018", "ATR057", "origin")):
    attrs.append(new_attr(f"ATR{n:03d}", f"{base}AppliesFrom", f"The first day this {what} applies, so that the {what} in force on a past date can be read. {KEPT} a {what}.",
                          "DATE", True, subject=subj, drq=drq, like=like))
    attrs.append(new_attr(f"ATR{n + 1:03d}", f"{base}AppliesUntil", f"The last day this {what} applies. It is empty while the {what} is still in force. {KEPT} a {what}.",
                          "DATE", False, subject=subj, drq=drq, like=like))
    n += 2
attrs.append(new_attr("ATR117", "ProductNutritionValuesMarket",
                      f"The market the value is declared for, where it is for a declaration. It is empty for a value used only in working out another. {KEPT} a nutrition value.",
                      "TEXT", False, subject="SBJ006", drq="DRQ009", like="ATR039"))
A["ATR001"]["definition"] = f"How much of the ingredient or packaging item goes into one unit of the product, such as one pack or one kilogram, in the unit shown beside it. {KEPT} a formulation line."
A["ATR035"]["definition"] = ("Whether the allergen is carried into the product by one of its ingredients, worked out from the allergens its ingredients carry. "
                             "For example, a biscuit declares wheat and milk and its flour carries wheat, so wheat is from an ingredient; milk, which no ingredient carries, is not. "
                             f"{KEPT} a product's allergen. It is worked out and never typed in.")
A["ATR108"]["definition"] = sub(A["ATR108"]["definition"], " It is text because the shared list of units holds no kilojoules, milligrams or micrograms.", "")
save("attributes", attrs)

lks: list[dict[str, Any]] = load("lookups")
for x in lks:
    for v in x["values"]:
        if v.get("code") == "USEBY":
            v["definition"] = sub(v["definition"], " After the date the food cannot be sold.", "")
save("lookups", lks)

srcs: list[dict[str, Any]] = load("sources")
for s_ in srcs:
    if s_["id"] == "SRC025":
        s_["why_included"] = sub(s_["why_included"], " It does not say that an ingredient's own life limits the product's, and the design does not assume it does.", "")
save("sources", srcs)

# ------------------------------------------------------------------ scope
scope: dict[str, Any] = load("scope")
SC: dict[str, dict[str, Any]] = {i["id"]: i for k in ("out_of_scope", "assumptions") for i in scope[k]}
SC["SCA001"]["statement"] = "Stock held at a supplier is not recorded here. This design is about definitions and declarations."
SC["SCA021"]["statement"] = "A product that is replaced by two products cannot be recorded with a single successor, because the Successor field on the Master record takes one product."
SC["SCA022"]["statement"] = sub(SC["SCA022"]["statement"], "(requirement REQ009)", "(requirement REQ058)")
SC["SCO011"]["statement"] = sub(SC["SCO011"]["statement"], "It is held on the general Master record as a Successor field,", "It is held on DDA's general record for any item, the Master record, as a Successor field,")
t_scope: str = json.dumps(scope, ensure_ascii=False)
t_scope = t_scope.replace("general Master record", "Master record")
scope = json.loads(t_scope)
n_o: int = max(int(i["id"][3:]) for i in scope["out_of_scope"]) + 1
scope["out_of_scope"].append({"id": f"SCO{n_o:03d}", "statement": "Certification held by a supplier's site, and notice that it has been lost. This design holds the certifications of products only.", "owned_by": "CPG Manufacturing and Supply Chain model"})
n_a: int = max(int(i["id"][3:]) for i in scope["assumptions"]) + 1
scope["assumptions"].append({"id": f"SCA{n_a:03d}", "statement": "Whether the wording on a pack misleads is judged by the regulatory lead. The design holds the wording and the claims and does not judge them."})
scope["terms"] = [
    {"id": "TRM001", "term": "Product", "meaning": "Anything the organisation sells, or buys in order to make something it sells. A product can be a finished good, an ingredient or a packaging item.", "held_as": ["DOM001", "SBJ001"], "defined_by": ["REQ001"], "data_requirements": ["DRQ001"]},
    {"id": "TRM002", "term": "Formulation, also called the recipe", "meaning": "The list of what goes into a product and how much of each. It is not the steps of making the product.", "held_as": ["REL001", "SBJ003"], "defined_by": ["REQ002"], "data_requirements": ["DRQ001", "DRQ003"]},
    {"id": "TRM003", "term": "Formulation version", "meaning": "One version of a product's formulation, with the date it applies from. A change to a recipe that does not make a different product is a new version.", "held_as": ["SBJ003", "ATR003"], "defined_by": ["REQ009"], "data_requirements": ["DRQ001", "DRQ006"]},
    {"id": "TRM004", "term": "Ingredient", "meaning": "A product while it goes into another product, or may go into one. A packaging item that goes into a product counts as an ingredient.", "held_as": ["ROL002", "REL001"], "defined_by": ["REQ001", "REQ005"], "data_requirements": ["DRQ001", "DRQ002"]},
    {"id": "TRM005", "term": "Made product", "meaning": "A product while the organisation makes it from other products.", "held_as": ["ROL001", "REL001"], "defined_by": ["REQ001"], "data_requirements": ["DRQ001"]},
    {"id": "TRM006", "term": "Variant", "meaning": "A product that is one size, format or pack count of a logical product. A variant is sold and counted on its own.", "held_as": ["ROL003", "REL002"], "defined_by": ["REQ035"], "data_requirements": ["DRQ006", "DRQ019"]},
    {"id": "TRM007", "term": "Logical product", "meaning": "A product that stands for a group of variants and holds what they share. It is never made, bought or sold itself, and it exists only where there are variants to group.", "held_as": ["ROL004", "REL002"], "defined_by": ["REQ035"], "data_requirements": ["DRQ006", "DRQ019"]},
    {"id": "TRM008", "term": "Logical and Local kind", "meaning": "The kind recorded for a product that groups variants or is one: Logical for the grouping, Local for a variant that can be sold. A product with no variants has no kind.", "held_as": ["SBJ022", "ATR098", "LKP019"], "defined_by": ["REQ035"], "data_requirements": ["DRQ032"]},
    {"id": "TRM009", "term": "A different product", "meaning": "A product whose identity differs from another's, so that it needs its own identifier and formulation. A change of net content, size, pack count or a certification mark that matters to the buyer, a recipe that differs between markets, or a recipe change that passes both tests, makes one.", "held_as": ["SBJ012", "ATR063", "ATR100", "ATR101", "SBJ002"], "defined_by": ["REQ009", "REQ052", "REQ053", "REQ058"], "data_requirements": ["DRQ006"]},
    {"id": "TRM010", "term": "Tolerance", "meaning": "How far a declared value is allowed to differ from the true value and still be correct.", "held_as": ["ATR040"], "defined_by": ["REQ016"], "data_requirements": ["DRQ009"]},
    {"id": "TRM011", "term": "Market", "meaning": "A country, or a wider region of the world, in which a product is intended to be sold, with the dates it is sold there.", "held_as": ["SBJ019", "LKP010", "LKP012"], "defined_by": ["REQ039"], "data_requirements": ["DRQ023"]},
    {"id": "TRM012", "term": "Sales channel", "meaning": "The kind of trade a product is sold through in a market, such as grocery, food service or online. It is not a named customer.", "held_as": ["SBJ020", "LKP013"], "defined_by": ["REQ039"], "data_requirements": ["DRQ023"]},
    {"id": "TRM013", "term": "Label item", "meaning": "Something a pack prints or must print in a market, such as the name of the food or the date mark, with whether the market requires it.", "held_as": ["SBJ007", "LKP004", "ATR105"], "defined_by": ["REQ054"], "data_requirements": ["DRQ007", "DRQ025"]},
    {"id": "TRM014", "term": "Allergen", "meaning": "A food that causes allergies, as each market's list names it. A product contains it or only may have it present.", "held_as": ["SBJ005", "LKP001", "LKP017", "LKP018"], "defined_by": ["REQ040", "REQ045", "REQ047"], "data_requirements": ["DRQ008", "DRQ029", "DRQ031"]},
    {"id": "TRM015", "term": "Nutrition value", "meaning": "The amount of a nutrient or of energy that a pack declares, for a stated amount of food, with how the value was arrived at.", "held_as": ["SBJ006", "LKP003", "LKP002"], "defined_by": ["REQ014", "REQ055"], "data_requirements": ["DRQ009"]},
    {"id": "TRM016", "term": "Sugars put in", "meaning": "In the United States, the sugars put into a food during making or packaged as such, within the total sugars. Sugars naturally in the food are not part of them.", "held_as": ["LKP003", "SBJ006"], "defined_by": ["REQ057"], "data_requirements": ["DRQ009"]},
    {"id": "TRM017", "term": "Claim and its kind", "meaning": "A statement on a pack about the food, of one of five kinds: about what it contains, a comparison, a relationship to health, a lower risk of disease, or the absence of a substance.", "held_as": ["SBJ008", "LKP006"], "defined_by": ["REQ017", "REQ018", "REQ048", "REQ056"], "data_requirements": ["DRQ010", "DRQ033"]},
    {"id": "TRM018", "term": "Claiming product and comparator", "meaning": "The product whose pack makes a comparison claim, and the product the claim is measured against.", "held_as": ["ROL007", "ROL008", "REL004"], "defined_by": ["REQ018"], "data_requirements": ["DRQ010"]},
    {"id": "TRM019", "term": "Authorised supplier", "meaning": "An organisation cleared to supply a particular ingredient or packaging item, for a stated period.", "held_as": ["ROL010", "REL005"], "defined_by": ["REQ027", "REQ028"], "data_requirements": ["DRQ014"]},
    {"id": "TRM020", "term": "Certification", "meaning": "A certification a product holds from another party, for a stated period. It can be revoked.", "held_as": ["ROL011", "ROL012", "REL006"], "defined_by": ["REQ033"], "data_requirements": ["DRQ016"]},
    {"id": "TRM021", "term": "Responsible business", "meaning": "The business a pack names as answerable for the product in a market: the business it is marketed under or, where that is not established in the market, the importer.", "held_as": ["ROL013", "ROL014", "REL007"], "defined_by": ["REQ042"], "data_requirements": ["DRQ026"]},
    {"id": "TRM022", "term": "Declared properties", "meaning": "What a supplier's document states about what it supplied, with who issued it and whether the organisation checked each statement.", "held_as": ["ROL016", "ROL017", "ROL018", "SBJ017", "REL008", "REL009"], "defined_by": ["REQ023", "REQ031"], "data_requirements": ["DRQ012"]},
    {"id": "TRM023", "term": "Shelf life and date mark", "meaning": "How long a product lasts under a storage condition, and the kind of date the pack shows for it, a use-by or a best-before date.", "held_as": ["SBJ009", "LKP005"], "defined_by": ["REQ024", "REQ026"], "data_requirements": ["DRQ013"]},
    {"id": "TRM024", "term": "Net quantity", "meaning": "How much food is in the pack, as the pack states it.", "held_as": ["ATR019"], "defined_by": ["REQ052"], "data_requirements": ["DRQ007"]},
]
save("scope", scope)

state: dict[str, Any] = load("state")
sm: str = state["summary"]
sm = sub(sm, "A change to a recipe makes a different product only where it alters the list of ingredients or an allergen statement, or moves a declared nutrition value beyond the tolerance the market allows, and the business expects its customers to notice. "
         "Any other recipe change is a new formulation version of the same product. A change of net content, size, pack count or a certification mark that matters to the buyer always makes a different product, and so does a recipe that differs between two markets.",
         "Over time, a change to a recipe makes a different product only where it alters the list of ingredients or an allergen statement, or moves a declared nutrition value beyond the tolerance the market allows, and the business expects its customers to notice. "
         "Any other change over time is a new formulation version of the same product. Two things always make a different product, whatever those tests say: a change of net content, size, pack count or a certification mark that matters to the buyer, "
         "and a recipe that differs between two markets (proposed, see SCQ006).")
sm = sub(sm, "It does not work a product's shelf life out from the shelf lives of its ingredients, because the rule depends on processing, which the sources do not describe.",
         "It holds a shelf life for each ingredient but does not use it to limit the product's, which stays a judgement for the quality manager.")
sm = sub(sm, "and holds the authorisation it relies on where one is needed.", "and holds the authorisation it relies on where one is needed. The third and fourth kinds are named as the European Union and the United Kingdom name them; the United States uses other names, set out in 5.6.")
state["summary"] = sm
for s_ in state["scenarios"]:
    if s_["id"] == "SCN022":
        s_["question"] = "A supplier changes what is inside an ingredient. Which products use it, so that their labels can be reviewed?"
save("state", state)

# ------------------------------------------------------------------ document wording
sp: Path = HERE / "static-source.md"
t: str = sp.read_text()
t = sub(t, "provides a single traceable review of one scoped area of a business: the business requirements that area works to, how those requirements translate into data requirements, and how those data requirements translate into a data model design.",
        "sets out the design for one area of a business: what the business needs, the data that needs, and the data model that holds it.")
t = sub(t, "This is the lite edition; the full edition, which adds the source validation, the findings on what DDA already holds and the conformance of the design to DDA's standards, is available on request.",
        "A full edition is available on request.")
t = sub(t, " Identifiers are not reused.", " Identifiers are never reissued, so a gap in a sequence is normal and does not mean text is missing.")
t = sub(t, "- [4 Data Requirements](#4-data-requirements)\n", "- [4 Data Requirements](#4-data-requirements)\n  - [4.1 Terms](#41-terms)\n  - [4.2 Data requirements](#42-data-requirements)\n")
sp.write_text(t)

rp: Path = HERE / "render.py"
r: str = rp.read_text()
r = sub(r, "Legal Entities and Documents are held in DDA already and are used by this design. This design adds to Documents a list of kinds of document and two relationships,",
        "Legal Entities and Documents are held in DDA already and are used by this design. This design adds to Documents a list of kinds of document, a concept for what a document declares and two relationships,")
r = sub(r, "The owner of the matter is asked to confirm both.", "The owner of the matter each concerns is asked to confirm both, in the same way as a requirement.")
r = sub(r, "Its description reads:", "The description proposed for it reads:")
r = sub(r, " The proposed manufacturing model is expected to add one more, for cases.", "")
r = sub(r, '"A product is Different"', '"A product is Different"') if False else r
r = sub(r, "the original's successor is recorded on its general record.", "the original's successor is recorded on its Master record (SCO011).")
r = sub(r, "The new declared sugars value, per 100 g for the United Kingdom and per serving for the United States, with how it was arrived at and how far it may vary.",
        "The new declared sugars value, once for the United Kingdom stated per 100 g and once for the United States stated per 55 g serving, each with the market, how it was arrived at and how far it may vary.")
r = sub(r, "a claim of reduced sugar that compares the biscuit with the original, with the difference worked out from the two declared sugars values.",
        "a claim of reduced sugar that names sugars as its nutrient and compares the biscuit with the original, which is the product it is compared with.")
r = sub(r, "| Mistakes it must prevent | Rule the design keeps |", "| Mistakes it guards against | Rule the design keeps |")
r = sub(r, 'when = {"current": "Today", "as-at": "On any past date", "both": "Today and on any past date"}',
        'when = {"current": "Today only", "as-at": "As at any date, including today", "both": "Today and as at any past date"}')
r = sub(r, "*When* says whether the answer is needed for today only, for any past date, or both.", "*When* says whether the answer is needed for today only, or as at any date including today.")
# section 4: terms table first, then the data requirements
r = sub(r, 'w("## 4 Data Requirements")\n    w("")\n', '''w("## 4 Data Requirements")
    w("")
    w("### 4.1 Terms")
    w("")
    w("The requirements use these terms. Each is given its meaning once here, with the requirements and data requirements that rest on it and how the design holds it: as an area, a role, a relationship, a concept, an attribute or a value in a list.")
    w("")
    w("| ID | Term | What it means | Defined by | Data requirements | Held in the design as |")
    w("|---|---|---|---|---|---|")
    held_name: dict[str, str] = {}
    held_kind: dict[str, str] = {}
    for d_ in doms:
        held_name[d_["id"]] = dname(d_["id"]); held_kind[d_["id"]] = "area"
    for x_ in roles:
        held_name[x_["id"]] = x_["name"]; held_kind[x_["id"]] = "role"
    for x_ in verbs:
        held_name[x_["id"]] = plain(x_["code"]); held_kind[x_["id"]] = "relationship"
    for x_ in subjects:
        held_name[x_["id"]] = plain(x_["code"]); held_kind[x_["id"]] = "concept"
    for x_ in lookups:
        held_name[x_["id"]] = LOOKUP_TITLE.get(x_["code"], plain(x_["code"])); held_kind[x_["id"]] = "list of values"
    for x_ in attrs:
        held_name[x_["id"]] = plain(x_["code"]); held_kind[x_["id"]] = "attribute"
    for t_ in scope["terms"]:
        held = "<br>".join(f"{held_kind[h]}: [{held_name[h]}](#{h.lower()})" for h in t_["held_as"])
        w(f"| {t_['id']} | **{t_['term']}** | {t_['meaning']} | {req_links(t_['defined_by'])} | {req_links(t_['data_requirements'])} | {held} |")
    w("")
    w("### 4.2 Data requirements")
    w("")
''')
r = sub(r, "def req_links(ids: list[str]) -> str:\n        return \" · \".join(link(i) for i in ids if i in req_by)", "def req_links(ids: list[str]) -> str:\n        return \" · \".join(link(i) for i in ids if i in req_by or i.startswith(\"DRQ\"))")
rp.write_text(r)
print("applied: reading 4 and terms; new scope items", f"SCO{n_o:03d}", f"SCA{n_a:03d}")
