"""Resolves the third independent reading (15 December 2026): requirement -> data requirement -> model wording, then document wording.

Usage: python3 apply_reading3_1215.py <package-dir>
"""
from __future__ import annotations

import json
import re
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


NEW_FIRST_TEST: str = "the list of ingredients or an allergen statement, or moved a declared nutrition value beyond the market's tolerance"

# ------------------------------------------------------------------ requirements
reqs: list[dict[str, Any]] = load("requirements")
R: dict[str, dict[str, Any]] = by_id(reqs)
assert "REQ058" not in R
R["REQ008"]["statement"] = "Variants of one product are sold in several sizes and pack formats, related to each other but identified and counted separately."
R["REQ035"]["statement"] = ("Variants of one product, which differ only in size, format or pack count, are grouped under a single logical product that is never sold itself. "
                            "Each variant is identified, formulated and labelled in its own right. A product that differs in recipe is a different product and is not grouped with the original as a variant.")
R["REQ009"]["statement"] = ("A change to the recipe of a product makes a different product only when both of these are true: the change alters the list of ingredients or an allergen statement, "
                            "or moves a declared nutrition value by more than the market's tolerance allows, and the business expects its customers or shoppers to tell the difference. "
                            "A small change that does neither, such as a little less salt that stays within the tolerance, is the same product. "
                            "These two tests decide changes made over time to the recipe of one product; a recipe that differs between markets is covered by REQ058.")
reqs.append({"id": "REQ058", "category": R["REQ009"]["category"], "owner": R["REQ009"]["owner"], "subgroup_id": R["REQ009"].get("subgroup_id"), "satisfied_by": R["REQ009"].get("satisfied_by", "model"),
             "status": "active", "withdrawn_reason": None,
             "statement": ("Where the recipes a product has in two markets differ, they are different products whether or not the two tests in REQ009 are met, because each market's pack declares its own recipe and identifiers distinguish products "
                           "whose declared information differs."),
             "source_ids": ["SRC065", "SRC066"]})
save("requirements", reqs)

# ------------------------------------------------------------------ data requirements
drqs: list[dict[str, Any]] = load("data-requirements")
D: dict[str, dict[str, Any]] = by_id(drqs)
D["DRQ006"]["business_requirement_ids"] = D["DRQ006"]["business_requirement_ids"] + ["REQ058"] if "REQ058" not in D["DRQ006"]["business_requirement_ids"] else D["DRQ006"]["business_requirement_ids"]
D["DRQ006"]["must_record"][2] = f"For each change, whether it altered {NEW_FIRST_TEST}, whether customers were expected to notice, and the reason"
D["DRQ009"]["must_answer"][1] = "Which nutrients does each market's declaration show, as the list of nutrients sets out?"
save("data-requirements", drqs)

# ------------------------------------------------------------------ roles, relationships, lookups
roles: list[dict[str, Any]] = load("roles")
RL: dict[str, dict[str, Any]] = by_id(roles)
RL["ROL013"]["definition"] = sub(RL["ROL013"]["definition"], "A product is a Labelled Product while it is marketed by another party named on its pack.",
                                 "A product is a Labelled Product while its pack names another party as answerable for it.")
save("roles", roles)
vbs: list[dict[str, Any]] = load("verbs")
V: dict[str, dict[str, Any]] = by_id(vbs)
V["REL007"]["forward_verb"] = "names as responsible"
V["REL007"]["inverse_verb"] = "is responsible for"
save("verbs", vbs)

# ------------------------------------------------------------------ subjects
sbj: list[dict[str, Any]] = load("subjects")
S: dict[str, dict[str, Any]] = by_id(sbj)
S["SBJ012"]["definition"] = sub(S["SBJ012"]["definition"], "of the two tests for a recipe change it met", "of the two tests for a recipe change it met") if False else S["SBJ012"]["definition"]
save("subjects", sbj)

# ------------------------------------------------------------------ attributes
attrs: list[dict[str, Any]] = load("attributes")
A: dict[str, dict[str, Any]] = by_id(attrs)
A["ATR001"]["definition"] = f"How much of the ingredient or packaging item is used to make one of the product, such as one pack or one kilogram, as the formulation states it, in the unit given beside it, as measured at the time of use. {KEPT} a formulation line."
A["ATR035"]["definition"] = ("Whether the allergen is carried into the product by one of its ingredients, worked out from the allergens its ingredients carry. "
                             "For example, a biscuit declares wheat and milk and its flour carries wheat, so wheat is from an ingredient; milk, which no ingredient carries, is not, and can be checked. "
                             "An allergen that an ingredient carries and the declaration leaves off is found by comparing the product's declaration with the allergens its ingredients carry. "
                             f"{KEPT} a product's allergen. It is worked out from the facts it names and is never typed in.")
A["ATR063"]["definition"] = sub(A["ATR063"]["definition"], "only when it altered the list of ingredients, an allergen statement or a declared nutrition value beyond the market's tolerance and customers were expected to notice",
                                f"only when it altered {NEW_FIRST_TEST}, and customers were expected to notice")
A["ATR100"]["definition"] = sub(A["ATR100"]["definition"], "something the pack must show: the list of ingredients, an allergen statement or a declared nutrition value by more than the market's tolerance allows.",
                                "something the pack must show: the list of ingredients or an allergen statement, or a declared nutrition value by more than the market's tolerance allows.")
A["ATR098"]["definition"] = sub(A["ATR098"]["definition"], "a Local product, a variant of a logical product that can be sold, chosen from a list.",
                                "a Local product, a variant of a logical product that can be sold, chosen from a list. Local here does not mean a local market.")
A["ATR108"]["definition"] = sub(A["ATR108"]["definition"], "according to the nutrient and the market.", "according to the nutrient and the market. It is text because the shared list of units holds no kilojoules, milligrams or micrograms.")
pass
A["ATR080"]["definition"] = A["ATR080"]["definition"]
save("attributes", attrs)
for fname in ("state", "derived", "baseline"):
    p: Path = PKG / f"{fname}.json"
    if p.exists():
        p.write_text(p.read_text().replace("ProductMarketsNation", "ProductMarketsNation"))

# ------------------------------------------------------------------ scope
scope: dict[str, Any] = load("scope")
SC: dict[str, dict[str, Any]] = {i["id"]: i for k in ("assumptions", "questions_unanswered") for i in scope[k]}
SC["SCA010"]["statement"] = ("Each variant of a product is a product in its own right. The logical product above them only groups them and is never made, bought or sold. "
                             "A product that differs in recipe is a different product and is not one of the variants of the original.")
SC["SCA016"]["statement"] = ("All allergen information about a product is held in one concept. A universal list holds each food once, and each market's list says which food, or which group of foods, each of its allergens is. "
                             "How an allergen came to be associated with a product is held as plain text.")
SC["SCA019"]["statement"] = ("Whether a health claim has the authorisation it needs is judged by the regulatory lead. The design holds a reference to the authorisation and does not check it against a register. "
                             "It does not identify the register that authorises a claim in Northern Ireland (SCQ004), and the reference is held whichever register it is.")
SC["SCA025"]["statement"] = ("That a recipe which differs between two markets makes two products (requirement REQ058) is this design's own reading of the identity rules, which distinguish products whose declared information differs. "
                             "The regulatory lead is asked to confirm it (SCQ006).")
scope["questions_unanswered"].append({"id": "SCQ006", "note": "Whether a recipe that differs between two markets makes two products, each with its own identifier and formulation (requirement REQ058 and assumption SCA025). It multiplies the products held for every market where the recipe differs.",
                                      "owner": "Regulatory lead"})
save("scope", scope)

state: dict[str, Any] = load("state")
sm: str = state["summary"]
sm = sub(sm, "Because every product records what it is made from, a change to an ingredient shows which products use it.", "Because each made product records its ingredients, a change to an ingredient shows which products use it. An ingredient here also covers a packaging item that goes into a product.")
sm = sub(sm, "only where it alters the list of ingredients, an allergen statement or a declared nutrition value beyond the tolerance the market allows, and the business expects its customers to notice.",
         "only where it alters the list of ingredients or an allergen statement, or moves a declared nutrition value beyond the tolerance the market allows, and the business expects its customers to notice.")
state["summary"] = sm
save("state", state)

# ------------------------------------------------------------------ document wording
sp: Path = HERE / "static-source.md"
t: str = sp.read_text()
t = sub(t, "In this document, DDA means the Data Design Authority, the central register where the company's data model is kept.",
        "In this document, DDA means the Data Design Authority, the central register where the company's data model is kept, and CPG means consumer packaged goods.")
t = sub(t, " Identifiers are not reused, so a gap in a sequence is an item the design does not hold.", " Identifiers are not reused.")
t = sub(t, "It has five parts.", "It has six parts.")
t = sub(t, "| Relationships | Expresses how they relate, as business verbs. | 5.4 |\n", "| Data requirements | States what the design must record, answer and guard against. | Section 4 |\n| Relationships | Expresses how they relate, as business verbs. | 5.4 |\n")
t = sub(t, "A *list of values* is a fixed set of allowed answers.", "A *list of values* is a controlled set of allowed answers, and a value is put on a list through DDA's change process. An *ingredient* also covers a packaging item that goes into a product.")
sp.write_text(t)

rp: Path = HERE / "render.py"
r: str = rp.read_text()
r = sub(r, 'w("Legal Entities is used as DDA holds it. Documents is used as DDA holds it, with a document type, a name, an issue date, and links to the organisation that issues each document and to what it declares. Products is held in DDA as an area but has no concepts yet, and this design adds them.")',
        'w("Legal Entities and Documents are held in DDA already and are used by this design. This design adds to Documents a list of kinds of document and two relationships, one to the organisation that issues a document and one to the products it declares properties of. Products is held in DDA as an area but has no concepts yet, and this design adds them.")')
r = sub(r, 'w("### 2.5 Assumptions")\n    w("")', 'w("### 2.5 Assumptions and design rules")\n    w("")\n    w("Some of these are assumptions that may prove untrue and others are rules the design follows. The owner of the matter is asked to confirm both.")\n    w("")')
r = sub(r, 'w("| ID | Assumption |")', 'w("| ID | Assumption or rule |")')
r = sub(r, 'w("### 2.6 What we need you to confirm")\n    w("")',
        'w("### 2.6 What we need you to confirm")\n    w("")\n'
        '    w("Each owner named in section 3 is asked to say, for each requirement, whether it applies, giving the identifier and a yes, a no or a correction. The items below are answered in the same way by the owner named beside each. Answers go to M&A Operating System (see 1.1).")\n    w("")')
r = sub(r, 'w("| ID | Category | Business requirement | Proposed owner | Sources |")\n    w("|---|---|---|---|---|")',
        'w("The requirements are grouped by category. The last column but one shows the data requirements in section 4 built to meet each.")\n    w("")\n    w("| ID | Category | Business requirement | Owner | Data requirements | Sources |")\n    w("|---|---|---|---|---|---|")')
r = sub(r, "{r['statement']} | {r['owner']} | {s} |", "{r['statement']} | {r['owner']} | {drq_links} | {s} |")
r = sub(r, '        s = ", ".join(f"[{i}]({src_by[i][\'url\']})" for i in r["source_ids"])\n',
        '        s = ", ".join(f"[{i}]({src_by[i][\'url\']})" for i in r["source_ids"])\n        drq_links = " · ".join(link(d["id"]) for d in drqs if r["id"] in d["business_requirement_ids"]) or "—"\n')
r = sub(r, 'The rules in the column headed Rule the design keeps are kept by how many of a concept may sit under another (5.5), by the dates kept on a relationship (5.4) and by the rules stated beside a fact in 5.7.',
        'Some of the rules in the column headed Rule the design keeps are built into the structure: how many of a concept may sit under another (5.5), the dates kept on a relationship (5.4) and the rules stated beside a fact (5.7). The rest, such as one picture for each side of a product in a period, are rules that the people who keep the data uphold. Where an answer is needed for a past date, the facts behind it are held with the dates they apply from and to.')
r = sub(r, 'Each list is a fixed set of allowed answers, so the same thing is always described the same way.', 'Each list is a controlled set of allowed answers, so the same thing is always described the same way.')
r = r.replace("| Why it is needed |", "| Serves |")
# worked example: summary of the rule with links, the grouping, and the nutrition basis
r = sub(r, 'w("**The requirements behind it.** " + " ".join(f"{req_by[i][\'statement\']} ({link(i)})" for i in ("REQ009", "REQ052", "REQ053") if i in req_by))',
        'w(f"**The requirements behind it.** A recipe change makes a different product only when it alters something the pack must show and the business expects customers to notice ({link(\'REQ009\')}); a change of net content, size, pack count or a certification mark that matters to the buyer always does ({link(\'REQ052\')}); and the business decides whether customers were expected to notice, and says why ({link(\'REQ053\')}).")')
r = sub(r, "whether it altered the ingredient list, an allergen statement or a declared nutrition value beyond the market's tolerance, whether customers were expected to notice, and the reason.",
        "whether it altered the list of ingredients or an allergen statement, or moved a declared nutrition value beyond the market's tolerance, whether customers were expected to notice, and the reason.")
r = sub(r, "| The reduced-sugar biscuit as a product of its own, a variant of the logical product Oat Biscuit, as the original is. |",
        "| The reduced-sugar biscuit as a product of its own. It is not grouped with the original under the logical product, because it differs in recipe and not only in size, format or pack count; the original's successor is recorded on its general record. |")
r = sub(r, "The new declared sugars value for 100 g, with how it was arrived at and how far it may vary.", "The new declared sugars value, per 100 g for the United Kingdom and per serving for the United States, with how it was arrived at and how far it may vary.")
r = sub(r, "it altered a declared nutrition value beyond the tolerance and customers were expected to notice", "it moved a declared nutrition value beyond the tolerance and customers were expected to notice")
rp.write_text(r)
print("applied: reading 3")
