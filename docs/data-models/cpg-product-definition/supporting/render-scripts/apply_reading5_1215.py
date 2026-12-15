"""Resolves the fifth independent reading (15 December 2026): JSON first, then the document wording.

Usage: python3 apply_reading5_1215.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
HERE: Path = Path(__file__).resolve().parent


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"expected exactly one match for: {old[:90]!r} (found {text.count(old)})"
    return text.replace(old, new)


NEW_MARKET_RULE: str = "a recipe whose ingredients or quantities differ between two markets"

reqs: list[dict[str, Any]] = load("requirements")
R: dict[str, dict[str, Any]] = {r["id"]: r for r in reqs}
R["REQ009"]["statement"] = ("A change to the recipe of a product makes a different product only when both tests are met. "
                            "First test: the change alters the list of ingredients or an allergen statement, or moves a declared nutrition value by more than the market's tolerance allows. "
                            "Second test: the business expects its customers or shoppers to tell the difference. "
                            "A small change that fails the first test, such as a little less salt that stays within the tolerance, is the same product. "
                            "These two tests decide changes made over time to the recipe of one product; a recipe whose ingredients or quantities differ between markets is covered by REQ058.")
R["REQ058"]["statement"] = ("Where the ingredients or the quantities of a product's recipe differ between two markets, the products sold in those markets are different products whether or not the two tests in REQ009 are met, "
                            "because the list of ingredients each pack declares then differs. A difference only in how the same recipe is declared, such as allergen names, nutrition units or label language, does not make a different product. "
                            "This is the design's own reading of the identity rules.")
R["REQ032"]["statement"] += " The loss of a site's certification is out of scope (SCO014)."
R["REQ057"]["statement"] = R["REQ057"]["statement"].replace("Some juice concentrate is left out, according to how the finished product uses it.",
                                                            "Some juice concentrate is not counted as sugars put in, according to how the finished product uses it.")
save("requirements", reqs)

sbj: list[dict[str, Any]] = load("subjects")
S: dict[str, dict[str, Any]] = {s["id"]: s for s in sbj}
S["SBJ012"]["definition"] = sub(S["SBJ012"]["definition"], "which of the two tests for a recipe change it met, and why.",
                                "which of the two tests for a recipe change it met, or whether the recipes differ between markets, and why.")
save("subjects", sbj)

attrs: list[dict[str, Any]] = load("attributes")
A: dict[str, dict[str, Any]] = {a["id"]: a for a in attrs}
A["ATR035"]["definition"] = ("Whether the allergen is carried into the product by one of its ingredients, worked out from the allergens its ingredients carry. "
                             "For example, a biscuit declares wheat as contained and milk as possibly present because of a shared production line. Its flour carries wheat, so wheat is from an ingredient; no ingredient carries milk, so milk is not. "
                             "This fact is kept in this one place for a product's allergen. It is worked out and never typed in.")
A["ATR063"]["definition"] = sub(A["ATR063"]["definition"], "a certification mark that matters to the buyer always does.",
                                "a certification mark that matters to the buyer always does, and so does a recipe whose ingredients or quantities differ between markets.")
save("attributes", attrs)

scope: dict[str, Any] = load("scope")
for q in scope["questions_unanswered"]:
    if q["id"] == "SCQ006":
        q["note"] = ("Whether a recipe whose ingredients or quantities differ between two markets makes two products, each with its own identifier and formulation (requirement REQ058 and assumption SCA025). "
                     "It multiplies the products held for every market where the recipe differs.")
for a in scope["assumptions"]:
    if a["id"] == "SCA004":
        a["statement"] = "The owners named in section 3 are proposals until they are confirmed (see 2.6)."
for t in scope["terms"]:
    if t["id"] == "TRM001":
        t["meaning"] = ("Anything the organisation sells, or buys in order to make something it sells. It also covers a part-made good the organisation makes and uses itself, and a logical product that groups variants. "
                        "A product can be a finished good, an ingredient or a packaging item.")
    if t["id"] == "TRM009":
        t["meaning"] = ("A product whose identity differs from another's, so that it needs its own identifier and formulation. A change of net content, size, pack count or a certification mark that matters to the buyer, "
                        "a recipe whose ingredients or quantities differ between markets, or a recipe change that passes both tests, makes one.")
save("scope", scope)

state: dict[str, Any] = load("state")
sm: str = state["summary"]
sm = sub(sm, "and a recipe that differs between two markets (proposed, see SCQ006).", "and a recipe whose ingredients or quantities differ between two markets (proposed, see SCQ006).")
sm = sub(sm, "which says whether a product that has variants is the logical product or a local one, a variant that can be sold.", "which says whether a product is the grouping (Logical) or one of the variants that can be sold (Local).")
state["summary"] = sm
for s in state["scenarios"]:
    if s["question"].startswith("A supplier changes what is inside an ingredient"):
        s["question"] = "A supplier changes what is inside an ingredient. Which products use it, so that their labels can be checked?"
save("state", state)

sp: Path = HERE / "static-source.md"
t: str = sp.read_text()
t = sub(t, "sets out the design for one area of a business: what the business needs, the data that needs, and the data model that holds it.",
        "sets out the design for one area of a business: what the business needs, the data it needs to keep, and the data model that holds it.")
t = sub(t, "| Document date |", "| Edition | Lite |\n| Document date |")
t = sub(t, "A full edition is available on request.", "This lite edition leaves out the checks of the sources and the conformance of the design to DDA's standards; the full edition, which adds them, is available on request.")
t = sub(t, "SBJ a concept (DDA's prefix, from \"subject\"), LKP a list of values, ATR an attribute and SRC a source.",
        "SBJ a concept (DDA's prefix, from \"subject\"), LKP a list of values, ATR an attribute, SRC a source and TRM a term. DMD, DMC, DMM and DLT in a link are DDA's own identifiers for a domain, a concept, a model and a list.")
sp.write_text(t)

rp: Path = HERE / "render.py"
r: str = rp.read_text()
r = sub(r, '"A supplier changes what is inside an ingredient. Which of our labels does that reach?"', '"A supplier changes what is inside an ingredient. Which products use it, so that their labels can be checked?"')
r = sub(r, "{words(n_lk_re)} existing {lists_word} of values.", "{words(n_lk_re)} existing {lists_word} of values unchanged.")
r = sub(r, "by 30% from 1 March 2027.", "by 30% from 1 March 2027, and withdraws the original on 28 February 2027.")
r = sub(r, "An arrow joins the two roles of a relationship, labelled with its verb, and runs between boxes wherever the two roles belong to different areas.",
        "An arrow joins the two roles of a relationship, labelled with its verb. Some arrows stay inside one box and some run between boxes.")
rp.write_text(r)
print("applied: reading 5")
