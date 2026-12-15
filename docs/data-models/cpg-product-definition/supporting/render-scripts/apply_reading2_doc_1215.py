"""Document wording and structure for the second independent reading (15 December 2026).

Usage: python3 apply_reading2_doc_1215.py <package-dir>
Edits render.py and static-source.md beside this script, plus the scenario questions in state.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
HERE: Path = Path(__file__).resolve().parent


def sub(text: str, old: str, new: str, *, count: int = 1) -> str:
    assert text.count(old) == count, f"expected {count} match(es) for {old[:90]!r}, found {text.count(old)}"
    return text.replace(old, new)


# ------------------------------------------------------------------ scenario questions and the allergen list introduction
state: dict[str, Any] = json.loads((PKG / "state.json").read_text())
for s in state["scenarios"]:
    if s["id"] == "SCN023":
        s["question"] = "If a recipe is reformulated to cut sugar by 30%, which products and claims about sugar does that reach?"
    if s["id"] == "SCN008":
        s["question"] = "Which allergens does each ingredient of this product carry, and does the product's declaration in each market include them?"
(PKG / "state.json").write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")
lk: list[dict[str, Any]] = json.loads((PKG / "lookups.json").read_text())
for x in lk:
    if x["id"] == "LKP001":
        x["definition"] = sub(x["definition"], "GB for the United Kingdom, Northern Ireland included, which is the country code of the United Kingdom, so the same food appears once for each market.",
                              "GB for the United Kingdom, Northern Ireland included, so the same food appears once for each market.")
(PKG / "lookups.json").write_text(json.dumps(lk, indent=2, ensure_ascii=False) + "\n")

# ------------------------------------------------------------------ static source
sp: Path = HERE / "static-source.md"
t: str = sp.read_text()
t = sub(t, "## Version\n", "## Document details\n")
t = sub(t, "| Domain | CPG - Product Definition |", "| Subject | CPG - Product Definition |")
t = sub(t, "**In brief.** This version is built from published sources alone: the owner named beside each requirement is proposed, and has not yet confirmed it.",
        "**In brief.** This edition is built from published sources alone: the owner named beside each requirement is proposed, and has not yet confirmed it.")
t = sub(t, "This is the lite edition. The full edition adds the source validation, the findings on what DDA already holds, the conformance of the design to DDA's standards, the exceptions and the data dictionary, and is available on request.",
        "This is the lite edition; the full edition, which adds the source validation, the findings on what DDA already holds and the conformance of the design to DDA's standards, is available on request.")
t = sub(t, "States what the business needs. In this version they are drawn from published sources, and the owner named beside each requirement is proposed.", "States what the business needs.")
t = sub(t, "\nBecause the requirements here come from published sources and not from the business's own stakeholders, the owners named in section 3 are asked to confirm that each applies.\n", "\n")
t = sub(t, "### 1.3 Summary of Findings", "### 1.3 Summary")
t = sub(t, "  - [1.3 Summary of Findings](#13-summary-of-findings)", "  - [1.3 Summary](#13-summary)")
t = sub(t, "  - [5.3 Canonical Roles](#53-canonical-roles)", "  - [5.3 Roles](#53-roles)")
t = sub(t, "  - [5.4 Role–Verb–Role Relationships](#54-roleverbrole-relationships)", "  - [5.4 Relationships Between Roles](#54-relationships-between-roles)")
t = sub(t, "### 5.3 Canonical Roles", "### 5.3 Roles")
t = t.replace("(#53-canonical-roles)", "(#53-roles)").replace("(#54-roleverbrole-relationships)", "(#54-relationships-between-roles)")
t = sub(t, "| Area | Concept | In DDA | What it is | Sits under | How many | Why it is needed |", "| Area | Concept | In DDA | What it is | Belongs under | How many | Why it is needed |")
t = sub(t, "(assumption SCA008)", "(requirement REQ020)")
sp.write_text(t)

# ------------------------------------------------------------------ render.py
rp: Path = HERE / "render.py"
r: str = rp.read_text()
r = sub(r, 'lines.index("### 1.3 Summary of Findings")', 'lines.index("### 1.3 Summary")')
r = sub(r, 'w("### 1.3 Summary of Findings")', 'w("### 1.3 Summary")')
old_q: str = r[r.index('    for q in ("We reformulate to cut sugar by 30%.'):r.index('        w(f"- {q}")')]
new_q: str = '''    for q in ("If a recipe is reformulated to cut sugar by 30%, which products and claims about sugar does that reach?",
              "Why was a change to a product treated as a different product, or as the same one?",
              "A supplier changes what is inside an ingredient. Which of our labels does that reach?",
              "Which allergens does each ingredient of this product carry, and does the declaration in each market include them?",
              "Which suppliers may supply this ingredient today, and which could on a past date?",
              "Which of this ingredient's stated properties did we check, and which did we take on the supplier's word?",
              "Where and through which channels is this product sold, and what must its pack say there?"):
'''
r = r.replace(old_q, new_q)

a: int = r.index('    # ---- 1.4 worked example')
b: int = r.index('    w("## 2 Scope")')
r = r[:a] + '''    # ---- 1.4 worked example
    w("### 1.4 A worked example")
    w("")
    w("The example follows one question from the business, through the requirements and data requirement behind it, to the facts the design keeps. The product and the values are an illustration, and are not data held by the design.")
    w("")
    sc_id = next(s for s in state["scenarios"] if s["question"].startswith("Why was this change treated"))
    w(f"**The question.** {sc_id['question']} A company reduces the sugar in its oat biscuit, a 200 g pack sold in the United Kingdom and the United States, by 30% from 1 March 2027.")
    w("")
    w("**The requirements behind it.** " + " ".join(f"{req_by[i]['statement']} ({link(i)})" for i in ("REQ009", "REQ052", "REQ053") if i in req_by))
    w("")
    w(f"**The data requirement.** {link('DRQ006')} says the design must keep, for each change to a product, whether it altered the ingredient list, an allergen statement or a declared nutrition value beyond the market's tolerance, whether customers were expected to notice, and the reason.")
    w("")
    w("**The outcome.** The cut altered the declared sugars well beyond the tolerance, and the business expected shoppers to notice, so the reduced-sugar biscuit is a different product from the original. "
      "A small change to the salt that stayed within the tolerance would instead be a new version of the same product's formulation.")
    w("")
    w("**What the design then holds.**")
    w("")
    w("| Kept in | What is kept |")
    w("|---|---|")
    w("| [Product](#sbj001) | The reduced-sugar biscuit as a product of its own, a variant of the logical product Oat Biscuit, as the original is. |")
    w("| [Product Identifiers](#sbj002) | Its own trade item number, because it is a different product. |")
    w("| [Product Formulation Versions](#sbj003) | Its own formulation: version 1, in force from 1 March 2027. |")
    w("| [Product Composition](#rel001) (relationship) | One line for each ingredient, such as wheat flour, with the quantity used and its unit, and the place of each food ingredient in the declared list. |")
    w("| [Product Nutrition Values](#sbj006) | The new declared sugars value for 100 g, with how it was arrived at and how far it may vary. |")
    w("| [Product Allergens](#sbj005) | In the United Kingdom, Cereals containing gluten (GB), which covers the oats and the wheat; in the United States, Wheat (US). |")
    w("| [Product Markets](#sbj019) | The United Kingdom from 1 March 2027, and the United States from the same day. |")
    w("| [Product Label Items](#sbj007) | The date mark in the United Kingdom, which the market requires, with what the pack prints. In the United States the date mark is not required. |")
    w("| [Product Claims](#sbj008) | In the United Kingdom, a claim of reduced sugar that compares the biscuit with the original, with the difference worked out from the two declared sugars values. |")
    w("| [Product Identity Changes](#sbj012) | The sugar reduction, recorded against the original product: it altered a declared nutrition value beyond the tolerance and customers were expected to notice, so it made a different product, and the reason is recorded. |")
    w("")

''' + r[b:]

r = sub(r, 'w("Legal Entities and Documents are used as DDA holds them. Products is held in DDA as an area but has no concepts yet, and this design adds them.")',
        'w("Legal Entities is used as DDA holds it. Documents is used as DDA holds it, with a document type, a name, an issue date, and links to the organisation that issues each document and to what it declares. Products is held in DDA as an area but has no concepts yet, and this design adds them.")')
r = sub(r, 'w("What the business must keep, the questions it must be able to answer, and the mistakes the design prevents. Each links back to the requirements it serves.")',
        'w("What the business must keep, the questions it must be able to answer, and the mistakes the design guards against. *When* says whether the answer is needed for today only, for any past date, or both. The rules in the column headed Rule the design keeps are kept by how many of a concept may sit under another (5.5), by the dates kept on a relationship (5.4) and by the rules stated beside a fact in 5.7. Each row links back to the requirements it serves.")')
r = sub(r, "| Mistakes it must prevent | How the design prevents them |", "| Mistakes it must prevent | Rule the design keeps |")
r = sub(r, 'if len(ss) < 2:', 'if len(ss) < 4:')
r = sub(r, 'w("One diagram per area: its main concept and the concepts beneath it. An arrow means the upper concept may have many of the lower one, or none, unless the arrow says otherwise. Only the concepts this design uses are shown.")',
        'w("One diagram for each area that has four or more concepts: its main concept and the concepts beneath it. An arrow means the upper concept may have many of the lower one, or none, unless the arrow says otherwise. Areas with fewer concepts are described in 5.5.")')
r = sub(r, 'w("### 5.3 Canonical Roles")', 'w("### 5.3 Roles")')
r = sub(r, 'w("### 5.4 Role–Verb–Role Relationships")', 'w("### 5.4 Relationships Between Roles")')
r = r.replace("(#53-canonical-roles)", "(#53-roles)")
r = sub(r, "| Area | Concept | In DDA | What it is | Sits under | How many | Why it is needed |", "| Area | Concept | In DDA | What it is | Belongs under | How many | Why it is needed |")
r = sub(r, 'Each fact is kept in one place only. *Required*', 'A fact is kept once as a fact. What the pack prints is kept separately as label text, so that a pack that disagrees with the fact can be seen. *Required*')
r = sub(r, '"| Attribute | What it holds | Kind of answer | Required | Why it is needed |"', '"| Attribute | What it holds | Type of answer | Required | Why it is needed |"')
r = sub(r, '" (the link)"', '" (relationship)"')
r = sub(r, 'w("Every statement in this design rests on at least one of these. Each title links to the source.")', 'w("Every requirement rests on at least one of these. Each title links to the source.")')
rp.write_text(r)
print("applied: document wording and structure")

# ------------------------------------------------------------------ follow-up edits made after the first validation
# the model description avoids change vocabulary, and each new scope item names the sources that support it
_scope: dict[str, Any] = json.loads((PKG / "scope.json").read_text())
_scope["model"]["description"] = _scope["model"]["description"].replace(
    "Which products use a changed ingredient, which claims are about a changed nutrient,", "Which products use a given ingredient, which claims are about a given nutrient,")
(PKG / "scope.json").write_text(json.dumps(_scope, indent=2, ensure_ascii=False) + "\n")
_src: list[dict[str, Any]] = json.loads((PKG / "sources.json").read_text())
for _x in _src:
    _extra: str | None = {"SRC064": "SCI014", "SRC018": "SCI014", "SRC020": "SCI015", "SRC065": "SCI016", "SRC066": "SCI016", "SRC016": "SCI017", "SRC017": "SCI017"}.get(_x["id"])
    if _extra and _extra not in _x["scope_ids"]:
        _x["scope_ids"].append(_extra)
(PKG / "sources.json").write_text(json.dumps(_src, indent=2, ensure_ascii=False) + "\n")

# the worked example and the summary ask the same question as the scenario and the data requirement
_Q_OLD: str = "Why was this change treated as a different product, or as the same one?"
_Q_NEW: str = "Why was a change to a product treated as a different product, or as the same one?"
_st: dict[str, Any] = json.loads((PKG / "state.json").read_text())
for _s in _st["scenarios"]:
    if _s["question"] == _Q_OLD:
        _s["question"] = _Q_NEW
(PKG / "state.json").write_text(json.dumps(_st, indent=2, ensure_ascii=False) + "\n")
_dq: list[dict[str, Any]] = json.loads((PKG / "data-requirements.json").read_text())
for _d in _dq:
    _d["must_answer"] = [_Q_NEW if q == _Q_OLD else q for q in _d["must_answer"]]
(PKG / "data-requirements.json").write_text(json.dumps(_dq, indent=2, ensure_ascii=False) + "\n")
_rp: Path = HERE / "render.py"
_r: str = _rp.read_text()
_r = _r.replace('startswith("Why was this change treated")', 'startswith("Why was a change to a product treated")')
_rp.write_text(_r)
