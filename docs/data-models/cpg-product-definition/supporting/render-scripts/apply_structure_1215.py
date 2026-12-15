"""Document structure changes from the independent reading (15 December 2026): F06, F09, F11, F16, F17, F22, F24, F26.

Edits render.py and static-source.md (this directory) and adds the questions the reader is asked to confirm to scope.json.
Usage: python3 apply_structure_1215.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PKG: Path = Path(sys.argv[1])
HERE: Path = Path(__file__).resolve().parent


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, old[:80]
    return text.replace(old, new)


# ---------------------------------------------------------------- scope: what the reader is asked to confirm
sp: Path = PKG / "scope.json"
scope = json.loads(sp.read_text())
assert not scope["questions_unanswered"]
scope["questions_unanswered"] = [
    {"id": "SCQ002", "note": "Whether this design is recorded in DDA as the governed definition of a consumer goods product. DDA's own review decides the change, and this is the business's agreement that it should be proposed.", "owner": "Data steward"},
    {"id": "SCQ003", "note": "Whether the commercial and digital marketing models named in section 2.3 exist, and whether they own what this design leaves out (assumption SCA006).", "owner": "Data steward"},
    {"id": "SCQ004", "note": "Which register authorises a health claim in Northern Ireland. The reference is held whichever register it is (assumption SCA019).", "owner": "Regulatory lead"},
    {"id": "SCQ005", "note": "Whether a pack rule that differs for Northern Ireland alone needs an entry of its own, now that Northern Ireland is held within the United Kingdom (assumption SCA014).", "owner": "Regulatory lead"},
]
sp.write_text(json.dumps(scope, indent=2, ensure_ascii=False) + "\n")

# ---------------------------------------------------------------- static source
sp2: Path = HERE / "static-source.md"
st: str = sp2.read_text()
st = sub(st, "| Method version | 31.5 |", "| Prepared by | M&A Operating System |")
st = sub(st, "In this document, DDA means the Data Design Authority, the central register where the company's data model is kept.",
         "In this document, DDA means the Data Design Authority, the central register where the company's data model is kept. This is the lite edition. The full edition adds the source validation, the findings on what DDA already holds, the conformance of the design to DDA's standards, the exceptions and the data dictionary, and is available on request.")
st = sub(st, "SBJ a concept, LKP a list of values", "SBJ a concept (DDA's prefix, from \"subject\"), LKP a list of values")
for old, new in [
    ("  - [2.6 Open questions](#26-open-questions)", "  - [2.6 What we need you to confirm](#26-what-we-need-you-to-confirm)"),
    ("  - [1.3 Summary of Findings](#13-summary-of-findings)", "  - [1.3 Summary of Findings](#13-summary-of-findings)\n  - [1.4 A worked example](#14-a-worked-example)"),
    ("    - [5.1.1 Domains Data Model](#511-domains-data-model)\n    - [5.1.2 Roles Data Model](#512-roles-data-model)\n    - [5.1.3 Concept Models by Domain](#513-concept-models-by-domain)",
     "    - [5.1.1 Roles Data Model](#511-roles-data-model)\n    - [5.1.2 Concept Models by Domain](#512-concept-models-by-domain)"),
    ("  - [5.2 Subject Domains](#52-subject-domains)", "  - [5.2 Areas](#52-areas)"),
    ("  - [5.6 Lookups and Values](#56-lookups-and-values)", "  - [5.6 Lists of Values](#56-lists-of-values)"),
    ("- [6 Outstanding Decisions](#6-outstanding-decisions)\n", ""),
]:
    st = sub(st, old, new)
a: int = st.index("### 1.1 About M&A Operating System")
b: int = st.index("### 1.3 Summary of Findings")
INTRO: str = """### 1.1 About M&A Operating System

M&A Operating System (MAOS) is a data advisory practice that helps organisations turn data into measurable business outcomes. It designs business-aligned data models and the governance around them. To learn more, visit [maoperatingsystem.com](https://www.maoperatingsystem.com) or write to [cdao-advisory@maoperatingsystem.com](mailto:cdao-advisory@maoperatingsystem.com).

### 1.2 About the MAOS Practical Data Modelling Approach

The approach turns business requirements into data requirements and then into a logical data model, in plain English, so that each part of the design can be followed back to the requirement that made it necessary and the source behind that requirement. It has five parts. The table says where each appears in this document.

| Part | What it does | Where in this document |
|---|---|---|
| Business requirements | States what the business needs. In this version they are drawn from published sources, and the owner named beside each requirement is proposed. | Section 3 and Appendix A |
| Areas and roles | Groups what the business keeps facts about into areas, and names the part each plays in a relationship. | 5.2 and 5.3 |
| Relationships | Expresses how they relate, as business verbs. | 5.4 |
| Lifecycle | Says when a role is taken on or ends, and keeps what varies over time with dates. There is no separate lifecycle model. | The note at the head of 5.3, the dates kept in 5.4 and assumption SCA005 |
| Logical data model | Sets out the concepts, the lists of values and the attributes. | 5.5, 5.6 and 5.7 |

Because the requirements here come from published sources and not from the business's own stakeholders, the owners named in section 3 are asked to confirm that each applies.

"""
st = st[:a] + INTRO + st[b:]
sp2.write_text(st)

# ---------------------------------------------------------------- render.py
rp: Path = HERE / "render.py"
r: str = rp.read_text()
r = sub(r, 'head = head.replace("  - [5.6 Lookups and Values](#56-lookups-and-values)\\n", "  - [5.6 Lookups and Values](#56-lookups-and-values)\\n  - [5.7 Attributes](#57-attributes)\\n")',
        'head = head.replace("  - [5.6 Lists of Values](#56-lists-of-values)\\n", "  - [5.6 Lists of Values](#56-lists-of-values)\\n  - [5.7 Attributes](#57-attributes)\\n")')
# 1.4 worked example, inserted before section 2
EXAMPLE: str = '''    # ---- 1.4 worked example
    w("### 1.4 A worked example")
    w("")
    w("The example follows one question from the business, through the requirements and data requirement behind it, to the facts the design keeps. The product and the values are an illustration, and are not data held by the design.")
    w("")
    sc_id = next(s for s in state["scenarios"] if s["question"].startswith("Why was this change treated"))
    drq6 = next(d for d in drqs if d["id"] == "DRQ006")
    w(f"**The question.** {sc_id['question']} A company reduces the sugar in its oat biscuit by 30%.")
    w("")
    w("**The requirements behind it.** " + " ".join(f"{req_by[i]['statement']} ({link(i)})" for i in ("REQ009", "REQ052", "REQ053") if i in req_by))
    w("")
    w(f"**The data requirement.** {link('DRQ006')} says the design must keep, for each change to a product, whether it altered what the pack must declare, whether customers were expected to notice, and the reason.")
    w("")
    w("**What the design then holds for the oat biscuit, a 200 g pack sold in the United Kingdom and the United States.**")
    w("")
    w("| Concept | What is kept for the example |")
    w("|---|---|")
    w(f"| [Product]({'#sbj001'}) | The oat biscuit, 200 g pack, a variant of the logical product Oat Biscuit. |")
    w("| [Product Composition](#rel001) | One line for each ingredient, such as wheat flour, with the quantity used and its unit, and the place of each food ingredient in the declared list. |")
    w("| [Product Formulation Versions](#sbj003) | The recipe in force from 1 March 2027. |")
    w("| [Product Allergens](#sbj005) | Wheat, which the product contains, named in the United Kingdom list and in the United States list. |")
    w("| [Product Markets](#sbj019) | The United Kingdom from 1 March 2027, and the United States from the same day. |")
    w("| [Product Label Items](#sbj007) | The date mark in the United Kingdom, which the market requires, with what the pack prints. In the United States the date mark is not required. |")
    w("| [Product Claims](#sbj008) | In the United Kingdom, a claim that the biscuit is a source of fibre, with the condition it rests on. |")
    w("| [Product Identity Changes](#sbj012) | The sugar reduction. It altered the declared nutrition and customers were expected to notice, so it made a different product, and the reason is recorded. A small change to the salt that altered neither would instead be a new version of the same product's formulation. |")
    w("")

'''
r = sub(r, '    w("## 2 Scope")', EXAMPLE + '    w("## 2 Scope")')
# 2.6
a = r.index('    w("### 2.6 Open questions")')
b = r.index("    # ---- 3 business requirements")
r = r[:a] + '''    w("### 2.6 What we need you to confirm")
    w("")
    if scope["questions_unanswered"]:
        w("| ID | What we need you to confirm | Who confirms |")
        w("|---|---|---|")
        for i in scope["questions_unanswered"]:
            w(f"| {i['id']} | {i['note']} | {i['owner']} |")
    else:
        w("None.")
    w("")

''' + r[b:]
# section 3 lead-in with who confirms what
r = sub(r, '''    w("| ID | Category | Business requirement | Proposed owner | Sources |")''',
        '''    by_owner: dict[str, dict[str, int]] = {}
    for q in reqs:
        by_owner.setdefault(q["owner"], {})
        by_owner[q["owner"]][q["category"]] = by_owner[q["owner"]].get(q["category"], 0) + 1
    w("| Who confirms | Requirements | Of which |")
    w("|---|---|---|")
    for o in sorted(by_owner):
        w(f"| {o} | {sum(by_owner[o].values())} | " + ", ".join(f"{c} {n}" for c, n in sorted(by_owner[o].items(), key=lambda x: (CAT_ORDER.index(x[0]) if x[0] in CAT_ORDER else 99))) + " |")
    w("")
    w("| ID | Category | Business requirement | Proposed owner | Sources |")''')
# diagrams: drop 5.1.1 domains diagram, renumber, label only where arrows differ
a = r.index('    w("#### 5.1.1 Domains Data Model")')
b = r.index('    w("#### 5.1.2 Roles Data Model")')
r = r[:a] + r[b:]
r = sub(r, '"#### 5.1.2 Roles Data Model"', '"#### 5.1.1 Roles Data Model"')
r = sub(r, '"#### 5.1.3 Concept Models by Domain"', '"#### 5.1.2 Concept Models by Domain"')
r = sub(r, "One diagram per area: its main concept and the concepts beneath it, each arrow saying how many of the lower concept the upper one may have. Only the concepts this design uses are shown.",
        "One diagram per area: its main concept and the concepts beneath it. An arrow means the upper concept may have many of the lower one, or none, unless the arrow says otherwise. Only the concepts this design uses are shown.")
r = sub(r, '''            w(f'  {s["id"]}("{plain(s["code"])}<br>{dname(d["id"]).upper()}")')''', '''            w(f'  {s["id"]}("{plain(s["code"])}")')''')
r = sub(r, '''                w(f'  {s["parent_id"]} -->|"{CARD[s["parent_cardinality"]]}"| {s["id"]}')''',
        '''                lab = "" if s["parent_cardinality"] == "ONE_TO_MANY_OPTIONAL" else f'|"{CARD[s["parent_cardinality"]]}"|'
                w(f'  {s["parent_id"]} -->{lab} {s["id"]}')''')
# 5.2
r = sub(r, 'w("### 5.2 Subject Domains")\n    w("")', 'w("### 5.2 Areas")\n    w("")\n    w("An area is what DDA calls a domain: a group of things the business keeps facts about.")\n    w("")')
r = sub(r, 'w("| Domain | In DDA | Main concept | What it covers | Roles | Concepts |")', 'w("| Area | In DDA | Main concept | What it covers | Roles | Concepts |")')
# 5.3 intro
r = sub(r, 'w("A role describes what something is while it is in a relationship. The same product can play several roles at once. Where a definition says a role is not another role, it means the two are different things, not that one product cannot play both. Each definition ends by saying when the role stops; what a product or organisation was remains on record.")',
        'w("A role describes what something is while it is in a relationship. The same product can play several roles at once, so where a definition says a role is separate from another, the two are different things and one product can be both. Something takes on a role when the relationship behind it starts and stops playing it when the relationship ends, and what it did while it played the role remains on record.")')
# 5.4 names the links
r = sub(r, '''        w(f"| {anchor(r['id'])}{r['id']} | {read} |''', '''        w(f"| {anchor(r['id'])}{r['id']}<br>**{plain(r['code'])}** | {read} |''')
r = sub(r, "those dates belong to the link and are not listed among its attributes in 5.7.", "those dates belong to the link and are not listed among its attributes in 5.7. The name under each ID is the link's own name, used in 5.6 and 5.7 where a link holds a list or facts.")
# 5.6
r = sub(r, 'w("### 5.6 Lookups and Values")', 'w("### 5.6 Lists of Values")')
r = sub(r, "the name beside it is that relationship's own group of facts, such as Product Composition for the lines of a formulation.", "the name beside it is the name of that relationship in 5.4, such as Product Composition for the lines of a formulation.")
# 6 removed
a = r.index('    # 6 decisions')
b = r.index("    # Appendix A")
r = r[:a] + r[b:]
rp.write_text(r)
print("structure changes applied")
