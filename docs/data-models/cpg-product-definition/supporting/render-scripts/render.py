#!/usr/bin/env python3
"""Build the DDA change package and render the lite Data Design Document from a package directory.

Usage: render.py <package-dir> <previous-document.md> <output.md>
The static text (introduction, principles table) is read from the previous document;
every figure and every table is projected from the package.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

Json = Any
BASE = "https://datadesign.maoperatingsystem.com/models"
CARD = {"ONE_TO_MANY_OPTIONAL": "may have many, or none", "ONE_TO_ONE_OPTIONAL": "may have one, or none"}
CARD_ROW = {"ONE_TO_MANY_OPTIONAL": "may have many, or none", "ONE_TO_ONE_OPTIONAL": "may have one, or none"}
REL_CARD = {"MANY_TO_MANY": "Many to many", "MANY_TO_ONE": "Many to one", "ONE_TO_MANY": "One to many", "ONE_TO_ONE": "One to one"}
SRC_TYPE = {"standard": "Industry standard", "regulatory": "Regulator or law", "practitioner": "Industry practice",
            "reference-model": "Reference model", "failure-account": "Industry practice"}
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
         11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen",
         18: "eighteen", 19: "nineteen", 20: "twenty", 21: "twenty-one", 22: "twenty-two", 23: "twenty-three", 24: "twenty-four"}
CAT_ORDER = ["Product", "Identity", "Specification", "Declaration", "Shelf life", "Sourcing", "Governance"]
LOOKUP_TITLE = {
    "DocumentTypes": "Kinds of document", "ProductClaimsTypes": "Kinds of claim", "ProductFoodBevAllergensAndSubstances": "Allergens and other substances by market", "UniversalAllergens": "Universal allergens", "ProductAllergensAndSubstancesPresenceTypes": "Whether an allergen or substance is contained or may be present",
    "ProductLabelItemsTypes": "Label items", "ProductNutritionValuesBasisTypes": "How a nutrition value was arrived at",
    "ProductNutritionValuesNutrientTypes": "Nutrients", "ProductShelfLivesDateMarkTypes": "Date marks",
    "ProductVariantsDifferenceTypes": "Ways variants differ", "MasterCrossRefTypes": "Identifier types",
    "UniversalCountryCodes": "Country codes", "UniversalUnitOfMeasureCodes": "Units of measure", "UniversalRegions": "Wider markets",
    "UniversalLanguageCodes": "Languages", "ProductChannelsTypes": "Sales channels", "ProductImagesSides": "Sides of a product picture",
    "ProductImagesFileTypes": "Picture file types", "ProductCPGDefinitionCPGProductTypes": "Kinds of consumer goods product",
}
LOOKUP_ORDER = ["DocumentTypes", "ProductClaimsTypes", "UniversalAllergens", "ProductFoodBevAllergensAndSubstances", "ProductAllergensAndSubstancesPresenceTypes", "ProductLabelItemsTypes", "ProductNutritionValuesBasisTypes",
                "ProductNutritionValuesNutrientTypes", "ProductShelfLivesDateMarkTypes", "ProductVariantsDifferenceTypes", "ProductCPGDefinitionCPGProductTypes", "MasterCrossRefTypes",
                "UniversalCountryCodes", "UniversalRegions", "UniversalLanguageCodes", "ProductChannelsTypes", "ProductImagesSides",
                "ProductImagesFileTypes", "UniversalUnitOfMeasureCodes"]


def load(p: Path) -> Json:
    return json.loads(p.read_text(encoding="utf-8"))




def words(n: int) -> str:
    return WORDS.get(n, str(n))


def plain(code: str) -> str:
    return re.sub(r"(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", code)


def anchor(i: str) -> str:
    return f'<a id="{i.lower()}"></a>'


def link(i: str) -> str:
    return f"[{i}](#{i.lower()})"


def article(w: str) -> str:
    return "an" if w[:1].lower() in "aeiou" else "a"


def active(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [x for x in items if x.get("status", "active") == "active"]


# ------------------------------------------------------------------ change package
def build_changeset(pkg: Path, countries: list[dict[str, Any]]) -> dict[str, Any]:
    subjects = active(load(pkg / "subjects.json"))
    verbs = active(load(pkg / "verbs.json"))
    attrs = active(load(pkg / "attributes.json"))
    lookups = active(load(pkg / "lookups.json"))
    roles = {r["id"]: r for r in load(pkg / "roles.json")}
    domains = {d["id"]: d for d in load(pkg / "domains.json")["domains"]}
    ops: list[dict[str, Any]] = []
    seq_of: dict[str, int] = {}

    def add(op: str, entity: str, local: str, dda: str | None, fields: dict[str, Any], deps: list[int]) -> int:
        n = len(ops) + 1
        ops.append({"seq": n, "op": op, "entity": entity, "local_id": local, "dda_id": dda, "fields": fields, "depends_on": deps})
        seq_of[local] = n
        return n

    for l in lookups:
        if l["dda_action"] == "create":
            vals = []
            for v in l["values"]:
                row = {"lookup_code": v["code"], "lookup_name": v["name"], "lookup_description": v["definition"]}
                if v.get("parent_lookup"):
                    row["lookup_parent"] = {"lookup_type": v["parent_lookup"], "lookup_code": v["parent_code"]}
                elif v.get("parent_code"):
                    row["lookup_parent_code"] = v["parent_code"]
                vals.append(row)
            lk_deps = sorted({seq_of[v["parent_lookup"]] for v in l["values"] if v.get("parent_lookup") and v["parent_lookup"] in seq_of})
            add("create", "lookupTypes", l["id"], None, {"lookup_type_code": l["code"], "lookup_type_name": l["code"],
                                                           "lookup_type_description": l["definition"], "lookups": vals}, lk_deps)
        elif l["dda_action"] == "extend":
            add("update", "lookupTypes", l["id"], l["dda_id"],
                {"lookups_to_add": [{"lookup_code": v["code"], "lookup_name": v["name"], "lookup_description": v["definition"]} for v in l["values"]]}, [])

    lk_by = {l["id"]: l for l in lookups}
    sb_by = {s["id"]: s for s in subjects}
    pending = [s for s in subjects if s["dda_action"] == "create"]
    done: set[str] = set()
    while pending:
        progressed = False
        for s in list(pending):
            par = s.get("parent_id")
            if par and sb_by[par]["dda_action"] == "create" and par not in done:
                continue
            f: dict[str, Any] = {"concept_code": s["code"], "concept_name": s["code"], "concept_description": s["definition"]}
            deps: list[int] = []
            if par:
                f["concept_parent"] = sb_by[par]["dda_id"] if sb_by[par]["dda_id"] else par
                f["concept_parent_rel"] = s["parent_cardinality"]
                if par in seq_of:
                    deps.append(seq_of[par])
            else:
                f["concept_parent"] = "DMC000000100"
                f["concept_parent_rel"] = "ONE_TO_ONE_OPTIONAL"
                f["concept_is_domain"] = domains[s["domain_id"]]["dda_id"]
            add("create", "concepts", s["id"], None, f, deps)
            done.add(s["id"])
            pending.remove(s)
            progressed = True
        if not progressed:
            raise SystemExit("concept parents do not resolve")

    def pascal(name: str) -> str:
        return "".join(w[:1].upper() + w[1:] for w in re.split(r"[^A-Za-z0-9]+", name) if w)

    def title(verb: str) -> str:
        return " ".join(w[:1].upper() + w[1:] for w in verb.split())

    used_roles = sorted({x for r in verbs for x in (r["source_role_id"], r["target_role_id"])})
    for rid in used_roles:
        ro = roles[rid]
        add("create", "roles", rid, None, {
            "role_code": "CPG" + pascal(ro["name"]), "role_name": ro["name"], "role_description": ro["definition"],
            "role_domains": [domains[d]["dda_id"] for d in ro["played_by_domain_ids"]]}, [])

    for order, r in enumerate(verbs, start=1):
        deps = [seq_of[r["source_role_id"]], seq_of[r["target_role_id"]]]
        add("create", "relationships", r["id"], None, {
            "relationship_code": r["code"], "relationship_name": r.get("name_override") or r["code"],
            "relationship_description": r["definition"],
            "relationship_domain": domains[r["source_domain_id"]]["dda_id"],
            "relationship_destination_domain": domains[r["destination_domain_id"]]["dda_id"],
            "relationship_forward_verb": title(r["forward_verb"]), "relationship_inverse_verb": title(r["inverse_verb"]),
            "relationship_source_role": r["source_role_id"], "relationship_target_role": r["target_role_id"],
            "relationship_source_role_plural": roles[r["source_role_id"]]["plural"], "relationship_target_role_plural": roles[r["target_role_id"]]["plural"],
            "relationship_cardinality": r["cardinality"], "relationship_dates": r["dates"], "relationship_order": order}, sorted(set(deps)))

    # the model that DDA already holds for this field gathers the relationships; its roles are reached through them
    model = load(pkg / "scope.json")["model"]
    model_text = model["description"]
    add("update", "models", model["dda_id"], model["dda_id"], {
        "model_name": model["name"], "model_description": model_text, "model_relationships": [r["id"] for r in verbs]}, [seq_of[r["id"]] for r in verbs])

    for a in attrs:
        f = {"attribute_code": a["code"], "attribute_name": a["code"], "attribute_fqn_name": a["code"],
             "attribute_description": a["definition"], "attribute_type": a["datatype"]}
        deps: list[int] = []
        if a["lookup_id"]:
            l = lk_by[a["lookup_id"]]
            f["attribute_lookup_type"] = l["dda_id"] if l["dda_id"] else l["id"]
            if a["lookup_id"] in seq_of:
                deps.append(seq_of[a["lookup_id"]])
        if a.get("classification"):
            f["attribute_class"] = a["classification"]
        if a["subject_id"]:
            f["attribute_concept"] = a["subject_id"]
            if a["subject_id"] in seq_of:
                deps.insert(0, seq_of[a["subject_id"]])
        else:
            f["attribute_relationship"] = a["relationship_id"]
            deps.insert(0, seq_of[a["relationship_id"]])
        add("create", "attributes", a["id"], None, f, deps)

    # each country in the existing country list names the region it sits in
    reg = seq_of.get("LKP012")
    for c in countries:
        add("update", "lookups", f"LKP010:{c['country_code']}", c["dda_id"],
            {"lookup_parent": {"lookup_type": "LKP012", "lookup_code": c["region_code"]}}, [reg] if reg else [])
    return {"spec_version": "31.5", "package_ref": "fnb-bdd", "apply_mode": "web-ui", "preconditions": [], "operations": ops}


# ------------------------------------------------------------------ document
def render(pkg: Path, prev: Path, changeset: dict[str, Any]) -> str:
    scope = load(pkg / "scope.json")
    sources = active(load(pkg / "sources.json"))
    reqs = active(load(pkg / "requirements.json"))
    drqs = active(load(pkg / "data-requirements.json"))
    doms = load(pkg / "domains.json")["domains"]
    doms = sorted(active(doms), key=lambda d: ["DOM001", "DOM003", "DOM002", "DOM004"].index(d["id"]))
    subjects = active(load(pkg / "subjects.json"))
    roles = active(load(pkg / "roles.json"))
    verbs = active(load(pkg / "verbs.json"))
    attrs = active(load(pkg / "attributes.json"))
    lookups = active(load(pkg / "lookups.json"))
    state = load(pkg / "state.json")
    baseline = load(pkg / "baseline.json")
    countries = load(pkg / "country-regions.json")
    bd = {d["dda_id"]: d for d in baseline["domains"]}
    dom_by = {d["id"]: d for d in doms}
    role_by = {r["id"]: r for r in roles}
    sb_by = {s["id"]: s for s in subjects}
    req_by = {r["id"]: r for r in reqs}
    src_by = {s["id"]: s for s in sources}
    prev_text = prev.read_text(encoding="utf-8")

    def dname(did: str) -> str:
        return plain(dom_by[did]["code"])

    def dda_link(kind: str, i: str | None) -> str:
        return "Defined here" if not i else f"[{i}]({BASE}/{kind}/{i})"

    def req_links(ids: list[str]) -> str:
        return " · ".join(link(i) for i in ids if i in req_by or i.startswith("DRQ"))

    out: list[str] = []
    w = out.append
    lines = prev_text.split("\n")

    # ---- cover, version, contents, introduction (static, with the dated rows replaced)
    start_13 = lines.index("### 1.3 Summary")
    head = "\n".join(lines[:start_13])
    today = datetime.date.today()
    head = re.sub(r"\| Document date \| [^|]+ \|", f"| Document date | {today.day} {today.strftime('%B %Y')} |", head)
    head = head.replace("what goes into it, what it must be, how long it lasts, who may supply its ingredients and what may be said about it on pack. The full",
                        "what goes into it, where it is sold, what it must be, how long it lasts, who may supply its ingredients and what may be said about it on pack. The full")
    head = re.sub(r"- \[Appendix B[^\n]*\n", "", head)
    head = head.replace("  - [5.6 Lists of Values](#56-lists-of-values)\n", "  - [5.6 Lists of Values](#56-lists-of-values)\n  - [5.7 Attributes](#57-attributes)\n")
    head = re.sub(r"  - \[Where the principles and the requirements could not be reconciled\][^\n]*\n", "", head)
    w(head.rstrip("\n"))
    w("")

    # ---- 1.3 summary
    n_concept_new = sum(1 for s in subjects if s["dda_action"] == "create")
    n_rel_new = sum(1 for r in verbs if r["dda_action"] == "create")
    n_lk_new = sum(1 for l in lookups if l["dda_action"] == "create")
    n_lk_ext = sum(1 for l in lookups if l["dda_action"] == "extend")
    ext_vals = sum(len(l["values"]) for l in lookups if l["dda_action"] == "extend")
    n_dom_re = sum(1 for d in doms if d["dda_action"] == "reuse")
    n_con_re = sum(1 for s in subjects if s["dda_action"] == "reuse")
    n_lk_re = sum(1 for l in lookups if l["dda_action"] == "reuse")
    w("### 1.3 Summary")
    w("")
    for para in str(state["summary"]).split("\n\n"):
        w(para.strip())
        w("")
    w("**What the business can answer with this design**")
    w("")
    for q in ("If a recipe is reformulated to cut sugar by 30%, which products and claims about sugar does that reach?",
              "Why was a change to a product treated as a different product, or as the same one?",
              "A supplier changes what is inside an ingredient. Which products use it, so that their labels can be checked?",
              "Which allergens and other flagged substances does each ingredient of this product carry, does the declaration in each market include them, and which statements does the market require for them?",
              "Which suppliers may supply this ingredient today, and which could on a past date?",
              "Which of this ingredient's stated properties did we check, and which did we take on the supplier's word?",
              "Where and through which channels is this product sold, and what must its pack say there?"):
        w(f"- {q}")
    w("")
    lists_word = "list" if n_lk_re == 1 else "lists"
    w(f"The design has {words(n_concept_new)} concepts, {words(len(roles))} roles, {words(n_rel_new)} relationships and {words(n_lk_new)} lists of values of its own, and sits in the {load(pkg / 'scope.json')['model']['name']} model. "
      f"It uses {words(n_dom_re)} existing domains, {words(n_con_re)} existing concepts and {words(n_lk_re)} existing {lists_word} of values from DDA, and extends {words(n_lk_ext)} others with {words(ext_vals)} values, listed in 5.6. In all, {words(n_con_re)} of the {words(len(subjects))} concepts and {words(n_lk_re + n_lk_ext)} of the {words(len(lookups))} lists already exist in DDA"
      + (f", and names the region each of the {len(countries)} countries in the existing country list sits in." if countries else "."))
    w("")
    w("|  | Count |")
    w("|---|---|")
    w(f"| Business requirements | {len(reqs)} |")
    w(f"| Data requirements | {len(drqs)} |")
    w(f"| Areas of the business covered (domains) | {len(doms)} ({n_dom_re} already in DDA) |")
    w(f"| Roles, meaning the part something plays in a relationship | {len(roles)} |")
    w(f"| Relationships between roles | {len(verbs)} |")
    w(f"| Concepts, meaning groups of related facts | {len(subjects)} ({n_con_re} already in DDA) |")
    w(f"| Lists of allowed values | {len(lookups)} ({n_lk_ext + n_lk_re} already in DDA) |")
    w(f"| Sources | {len(sources)} |")
    w("")

    # ---- 2 scope
    # ---- 1.4 worked example
    w("### 1.4 A worked example")
    w("")
    w("The example follows one question from the business, through the requirements and data requirement behind it, to the facts the design keeps. The product and the values are an illustration, and are not data held by the design.")
    w("")
    sc_id = next(s for s in state["scenarios"] if s["question"].startswith("Why was a change to a product treated"))
    w(f"**The question.** {sc_id['question']} A company reduces the sugar in its oat biscuit, a 200 g pack sold in the United Kingdom and the United States, by 30% from 1 March 2027, and withdraws the original on 28 February 2027.")
    w("")
    w(f"**The requirements behind it.** A recipe change makes a different product only when it alters something the pack must show and the business expects customers to notice ({link('REQ009')}); a change of net content, size, pack count or a certification mark that matters to the buyer always does ({link('REQ052')}); and the business decides whether customers were expected to notice, and says why ({link('REQ053')}).")
    w("")
    w(f"**The data requirement.** {link('DRQ006')} says the design must keep, for each change to a product, whether it altered the list of ingredients or an allergen statement, or moved a declared nutrition value beyond the market's tolerance, whether customers were expected to notice, and the reason.")
    w("")
    w("**The outcome.** The cut altered the declared sugars well beyond the tolerance, and the business expected shoppers to notice, so the reduced-sugar biscuit is a different product from the original. "
      "A small change to the salt that stayed within the tolerance would instead be a new version of the same product's formulation.")
    w("")
    w("**What the design then holds.**")
    w("")
    w("| Kept in | What is kept |")
    w("|---|---|")
    w("| [Product](#sbj001) | The reduced-sugar biscuit as a product of its own. It is not grouped with the original under the logical product, because its recipe change made it a different product and not only a different size, format or pack count; the original's successor is recorded on DDA's general record for the item (SCO011). |")
    w("| [Product Identifiers](#sbj002) | Its own trade item number, because it is a different product. |")
    w("| [Product Formulation Versions](#sbj003) | Its own formulation: version 1, in force from 1 March 2027. |")
    w("| [Product Composition](#rel001) (relationship) | One line for each ingredient, such as wheat flour, with the quantity used and its unit, and the place of each food ingredient in the declared list. |")
    w("| [Product Nutrition Values](#sbj006) | The new declared sugars value, once for the United Kingdom stated per 100 g and once for the United States stated per 55 g serving, each with the market, how it was arrived at and how far it may vary. |")
    w("| [Product Allergens And Substances](#sbj005) | In the United Kingdom, Cereals containing gluten (GB), which covers the oats and the wheat, and Added sugars (GB); in the United States, Wheat (US) and Added sugars (US). Both added sugars entries are there because the recipe still puts sugar in. The wheat flour, as an ingredient, has its own entries, for example Wheat (US). |")
    w("| [Product Markets](#sbj019) | The United Kingdom from 1 March 2027, and the United States from the same day. The original's sales in each market end on 28 February 2027. |")
    w("| [Product Label Items](#sbj007) | The date mark in the United Kingdom, which the market requires, with what the pack prints. In the United States the date mark is not required. |")
    w("| [Product Claims](#sbj008) | In the United Kingdom, a claim of reduced sugar that names sugars as its nutrient and compares the biscuit with the original, which is the product it is compared with. |")
    w("| [Product Identity Changes](#sbj012) | The sugar reduction, recorded against the original product: it moved a declared nutrition value beyond the tolerance and customers were expected to notice, so it made a different product, and the reason is recorded. |")
    w("")

    w("## 2 Scope")
    w("")
    w("### 2.1 The business")
    w("")
    w(scope["business"])
    w("")
    w("### 2.2 In scope")
    w("")
    w("| ID | In scope |")
    w("|---|---|")
    for i in scope["in_scope"]:
        w(f"| {i['id']} | {i['statement']} |")
    w("")
    w("### 2.3 Out of scope")
    w("")
    w("What this design leaves out, and the model that is intended to own it. CPG Manufacturing and Supply Chain is the companion to this model, and Master data and the universal core data model are DDA's own. Whether the commercial and digital marketing models exist is not known (SCQ003).")
    w("")
    w("| ID | Out of scope | Owned by another model |")
    w("|---|---|---|")
    for i in scope["out_of_scope"]:
        w(f"| {i['id']} | {i['statement']} | {i['owned_by']} |")
    w("")
    w("### 2.4 Shared with other models")
    w("")
    w("Legal Entities and Documents are held in DDA already and are used by this design. The design extends Documents with a list of kinds of document, a concept for what a document declares and two relationships, one to the organisation that issues a document and one to the products it declares properties of. Products is held in DDA as an area, and the design supplies its concepts.")
    w("")
    w("| ID | Shared area | In DDA |")
    w("|---|---|---|")
    for i in scope["shared_objects"]:
        w(f"| {i['id']} | {i['name'].title()} | [{i['dda_id']}]({BASE}/domains/{i['dda_id']}) |")
    w("")
    w("### 2.5 Assumptions and design rules")
    w("")
    w("Each entry is an assumption that may prove untrue, a design rule the design follows, or a limit on what the design does.")
    w("")
    w("| ID | Kind | Assumption, rule or limit |")
    w("|---|---|---|")
    for i in scope["assumptions"]:
        w(f"| {i['id']} | {i['kind']} | {i['statement']} |")
    w("")
    w("### 2.6 Open points")
    w("")
    w("Each point below is open and changes what the design holds or leaves out. The owner named beside it is the one who can answer.")
    w("")
    if scope["questions_unanswered"]:
        w("| ID | Open point | Who can answer |")
        w("|---|---|---|")
        for i in scope["questions_unanswered"]:
            w(f"| {i['id']} | {i['note']} | {i['owner']} |")
    else:
        w("None.")
    w("")

    # ---- 3 business requirements
    w("## 3 Business Requirements")
    w("")
    w("These are the requirements the business is subject to, and the owner named beside each is the role that answers for it. Most of these are obligations the business is subject to and can be checked against the source beside them. Two are not: REQ053 records a decision the business makes, and REQ058 is the design's own reading, open until SCQ006 is answered. Requirements are grouped by category, so the numbers are not in order. Each owner is a role in the business and not a person, and the table below shows the kinds of requirement each answers for. Which rules apply to a product depends on the market it is sold in (requirement REQ020).")
    w("")
    by_owner: dict[str, dict[str, int]] = {}
    for q in reqs:
        by_owner.setdefault(q["owner"], {})
        by_owner[q["owner"]][q["category"]] = by_owner[q["owner"]].get(q["category"], 0) + 1
    w("| Owner | Requirements | Of which |")
    w("|---|---|---|")
    for o in sorted(by_owner):
        w(f"| {o} | {sum(by_owner[o].values())} | " + ", ".join(f"{c} {n}" for c, n in sorted(by_owner[o].items(), key=lambda x: (CAT_ORDER.index(x[0]) if x[0] in CAT_ORDER else 99))) + " |")
    w("")
    w("The requirements are grouped by category. The last column but one shows the data requirements in section 4 built to meet each.")
    w("")
    w("| ID | Category | Business requirement | Owner | Data requirements | Sources |")
    w("|---|---|---|---|---|---|")
    for r in sorted(reqs, key=lambda r: (CAT_ORDER.index(r["category"]) if r["category"] in CAT_ORDER else 99, r["id"])):
        s = ", ".join(f"[{i}]({src_by[i]['url']})" for i in r["source_ids"])
        drq_links = " · ".join(link(d["id"]) for d in drqs if r["id"] in d["business_requirement_ids"]) or "—"
        w(f"| {anchor(r['id'])}{r['id']} | {r['category']} | {r['statement']} | {r['owner']} | {drq_links} | {s} |")
    w("")

    # ---- 4 data requirements
    w("## 4 Data Requirements")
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
    w("What the business must keep, the questions it must be able to answer, and the mistakes the design guards against. *When* says whether the answer is needed for today only, or as at any date including today. Each rule in the column headed Rule the design keeps is marked Built in, where the structure itself prevents the breach (a fact that must be given, or how many of a concept may sit under another, 5.5), or Kept by people, where the people who keep the data uphold it, such as one picture for each side of a product in a period. Where an answer is needed for a past date, the facts behind it are held with the date they apply from and, where there is one, the date they apply to. Each row links back to the requirements it serves.")
    w("")
    w("| ID | The business must keep | It must be able to answer | When | Mistakes it guards against | Rule the design keeps | Requirements |")
    w("|---|---|---|---|---|---|---|")
    when = {"current": "Today only", "as-at": "As at any date, including today", "both": "As at any date, including today"}

    def cell(items: list[str]) -> str:
        return "<br>".join(items) if items else "—"

    for d in drqs:
        w(f"| {anchor(d['id'])}{d['id']} | {cell(d['must_record'])} | {cell(d['must_answer'])} | {when[d['temporality']]} | {cell(d['must_prevent'])} | {cell(d['prevent_how'])} | {req_links(d['business_requirement_ids'])} |")
    w("")

    # ---- 5 data model
    w("## 5 Data Model")
    w("")
    sect5 = prev_text.split("## 5 Data Model\n\n")[1].split("\n\n### 5.1 Diagrams")[0]
    w(sect5)
    w("")
    mdl = load(pkg / "scope.json")["model"]
    w(f"**The model.** The design sits in the model **{mdl['name']}** ({mdl['dda_id']}), which gathers the {words(len(verbs))} relationships in 5.4; the {words(len(roles))} roles in 5.3 are reached through them. The model is described as:")
    w("")
    w(f"> {mdl['description']}")
    w("")
    w("### 5.1 Diagrams")
    w("")
    w("The diagrams come first, as a map of the model. The tables that follow give every area, role, relationship and concept in full: areas in 5.2, roles in 5.3, relationships in 5.4, concepts in 5.5, lists of values in 5.6 and attributes in 5.7.")
    w("")
    w("#### 5.1.1 Roles Data Model")
    w("")
    w("One diagram of every role. Each box is an area of the business, and holds the roles that area plays. An arrow joins the two roles of a relationship, labelled with its verb. Some arrows stay inside one box and some run between boxes. The same product can play several roles at once, which is why its roles share a box.")
    w("")
    w("```mermaid")
    w("flowchart LR")
    for d in doms:
        rs = [r for r in roles if d["id"] in r["played_by_domain_ids"]]
        if not rs:
            continue
        w(f'  subgraph SG{d["id"]}["{dname(d["id"])}"]')
        for r in rs:
            w(f'    {r["id"]}("{r["name"]}")')
        w("  end")
    for r in verbs:
        w(f'  {r["source_role_id"]} -->|{r["forward_verb"]}| {r["target_role_id"]}')
    w("```")
    w("")
    w("#### 5.1.2 Concept Models by Domain")
    w("")
    w("One diagram for each area that has four or more concepts: its main concept and the concepts beneath it. An arrow means the upper concept may have many of the lower one, or none, unless the arrow says otherwise. Areas with fewer concepts are described in 5.5.")
    w("")
    for d in doms:
        ss = [s for s in subjects if s["domain_id"] == d["id"]]
        if len(ss) < 4:
            continue
        w(f"**{dname(d['id'])}**")
        w("")
        w("```mermaid")
        w("flowchart LR")
        for s in ss:
            w(f'  {s["id"]}("{plain(s["code"])}")')
        for s in ss:
            if s["parent_id"]:
                lab = "" if s["parent_cardinality"] == "ONE_TO_MANY_OPTIONAL" else f'|"{CARD[s["parent_cardinality"]]}"|'
                w(f'  {s["parent_id"]} -->{lab} {s["id"]}')
        w("```")
        w("")

    # 5.2 domains
    w("### 5.2 Areas")
    w("")
    w("An area is what DDA calls a domain: a group of things the business keeps facts about.")
    w("")
    w("| Area | DDA record | Main concept | What it covers | Roles | Concepts |")
    w("|---|---|---|---|---|---|")
    for d in doms:
        nr = len([r for r in roles if d["id"] in r["played_by_domain_ids"]])
        ns = len([s for s in subjects if s["domain_id"] == d["id"]])
        w(f"| {anchor(d['id'])}{d['id']}<br>**{dname(d['id'])}** | {dda_link('domains', d['dda_id'])} | {plain(sb_by[d['anchor_subject_id']]['code'])} | {d['used_here']} | [{nr}](#53-roles) | [{ns}](#55-concepts) |")
    w("")

    # 5.3 roles
    w("### 5.3 Roles")
    w("")
    w("A role describes what something is while it is in a relationship. The same product can play several roles at once, such as a Made Product that is also an Ingredient. Where a definition says a role is separate from another, the two are different parts, and the same thing does not always play both. Something takes on a role when the relationship behind it starts and stops playing it when the relationship ends, and where the relationship keeps dates (5.4) what it did while it played the role remains on record.")
    w("")
    w("| Area | Role | What it means | Requirements |")
    w("|---|---|---|---|")
    for r in roles:
        area = dname(r["played_by_domain_ids"][0])
        w(f"| {area} | {anchor(r['id'])}{r['id']}<br>**{r['name']}** | {r['definition']} | {req_links(r['stated_in'])} |")
    w("")

    # 5.4 relationships
    w("### 5.4 Relationships Between Roles")
    w("")
    w("Each relationship reads as two sentences, one in each direction. *How many* says how many on one side can link to the other. *Dates kept* says whether each link records when it starts and stops; those dates belong to the link and are not listed among its attributes in 5.7. The name under each ID is the link's own name, used in 5.6 and 5.7 where a link holds a list or facts.")
    w("")
    w("| ID | How it reads | How many | Dates kept | Serves | DDA record |")
    w("|---|---|---|---|---|---|")

    def rl(r: dict[str, Any], plural: bool) -> str:
        nm = r["plural"] if plural else r["name"]
        return f"[{nm.lower()}](#{r['id'].lower()})"

    for r in verbs:
        s, t = role_by[r["source_role_id"]], role_by[r["target_role_id"]]
        card = r["cardinality"]
        fwd_obj_plural = card not in ("MANY_TO_ONE", "ONE_TO_ONE")
        inv_obj_plural = card not in ("ONE_TO_MANY", "ONE_TO_ONE")
        a1 = article(s["name"]).capitalize()
        fwd_obj = rl(t, True) if fwd_obj_plural else f"{article(t['name'])} {rl(t, False)}"
        a2 = article(t["name"]).capitalize()
        inv_obj = rl(s, True) if inv_obj_plural else f"{article(s['name'])} {rl(s, False)}"
        read = f"{a1} {rl(s, False)} {r['forward_verb']} {fwd_obj}.<br>{a2} {rl(t, False)} {r['inverse_verb']} {inv_obj}."
        w(f"| {anchor(r['id'])}{r['id']}<br>**{plain(r['code'])}** | {read} | {REL_CARD[card]} | {'Yes' if r['dates'] else 'No'} | {' · '.join(link(i) for i in r['data_requirement_ids'])} | {dda_link('relationships', r['dda_id'])} |")
    w("")

    # 5.5 concepts
    w("### 5.5 Concepts")
    w("")
    w("Every concept the design uses, whether DDA already has it or the design adds it. The code beneath each name is its DDA name. Some facts are kept on the link between two products or organisations and not on a concept: these are the nine relationships in 5.4, of which seven carry facts of their own, and those facts are in 5.7. The attributes of Legal Entity, its identifiers and its address are held in DDA and are not repeated here.")
    w("")
    w("| Area | Concept | DDA record | What it is | Belongs under | How many | Serves |")
    w("|---|---|---|---|---|---|---|")
    singular = {"SBJ019": "product market", "SBJ001": "product", "SBJ013": "legal entity", "SBJ016": "document"}
    for d in doms:
        for s in [x for x in subjects if x["domain_id"] == d["id"]]:
            text = s["definition"] or s.get("used_here") or ""
            if s["parent_id"]:
                p = sb_by[s["parent_id"]]
                under = plain(p["code"]).replace("Product ", "Product ") if False else plain(p["code"])
                under_cell = under if p["code"] not in ("Product", "LegalEntity", "Document") else plain(p["code"])
                pn = singular.get(p["id"], plain(p["code"]).lower())
                how = f"Each {pn} {CARD_ROW[s['parent_cardinality']]}"
            else:
                under_cell, how = "—", "—"
            nm = plain(s["code"])
            w(f"| {dname(d['id'])} | {anchor(s['id'])}{s['id']}<br>**{nm}**<br>{s['code']} | {dda_link('concepts', s['dda_id'])} | {text} | {under_cell} | {how} | {' · '.join(link(i) for i in s['data_requirement_ids'])} |")
    w("")

    # 5.6 lookups
    w("### 5.6 Lists of Values")
    w("")
    w("Each list is a controlled set of allowed answers, so the same thing is always described the same way. Where a list is used by a relationship rather than a concept, the name beside it is the name of that relationship in 5.4, such as Product Composition for the lines of a formulation.")
    w("")
    lk_by = {l["code"]: l for l in lookups}
    rel_by = {r["id"]: r for r in verbs}
    for code in LOOKUP_ORDER:
        l = lk_by.get(code)
        if not l:
            continue
        w(f"#### {LOOKUP_TITLE[code]}")
        w("")
        if l["dda_action"] == "extend":
            if code == "MasterCrossRefTypes":
                w("The existing list of identifier types covers identifiers of legal entities. The design adds three types for products: the trade item number, the organisation's own material number and a supplier's part number.")
            else:
                w(l["definition"] + f" The design's {words(len(l['values']))} values in it are listed below.")
        elif l["dda_action"] == "reuse":
            w(l.get("used_here") or "")
        else:
            w(l["definition"])
        w("")
        used: list[str] = []
        for a in sorted(attrs, key=lambda x: 0 if x["subject_id"] else 1):
            if a["lookup_id"] == l["id"]:
                if a["subject_id"]:
                    nm = plain(sb_by[a["subject_id"]]["code"])
                else:
                    nm = plain(rel_by[a["relationship_id"]]["code"])
                if nm not in used:
                    used.append(nm)
        for other in lookups:
            if any(x.get("parent_lookup") == l["id"] for x in other["values"]) and LOOKUP_TITLE[other["code"]] not in used:
                used.append(LOOKUP_TITLE[other["code"]].lower() + " (each allergen in it names one of these, and the substances name none)")
        w("| List | DDA record | Used for |")
        w("|---|---|---|")
        w(f"| {anchor(l['id'])}{l['id']} {l['code']} | {dda_link('lookup-types', l['dda_id'])} | {', '.join(used)} |")
        w("")
        if l["dda_action"] == "reuse":
            w("The values are kept in DDA and are not repeated here.")
            w("")
            if code == "UniversalCountryCodes" and countries:
                w(f"This design also names the region each of the {len(countries)} countries sits in, using the list of regions below. The region is the country's parent in the list. The mapping is held in the change package.")
                w("")
            continue
        if l["dda_action"] == "extend":
            w("Values of this design in the existing list:")
            w("")
        w("| Value | Meaning |")
        w("|---|---|")
        lk_names = {x["id"]: {y["code"]: y["name"] for y in x["values"]} for x in lookups}
        for v in l["values"]:
            note = ""
            if v.get("parent_lookup"):
                note = f"<br>*Universal allergen: {lk_names[v['parent_lookup']][v['parent_code']]}*"
            elif v.get("parent_code"):
                note = f"<br>*Part of: {lk_names[l['id']][v['parent_code']]}*"
            w(f"| **{v['name']}**<br>{v['code']} | {v['definition']}{note} |")
        w("")
        if code == "UniversalRegions" and countries:
            conts = {v["code"]: v["name"] for v in l["values"] if not v.get("parent_code")}
            counts: dict[str, int] = {}
            for c in countries:
                counts[c["region_code"]] = counts.get(c["region_code"], 0) + 1
            w("Each country in the country list sits in one region, and each region on one continent. The number of countries in each region:")
            w("")
            w("| Region | Continent | Countries |")
            w("|---|---|---|")
            for v in l["values"]:
                if v.get("parent_code") and v["code"] != "EU":
                    w(f"| {v['name']} | {conts[v['parent_code']]} | {counts.get(v['code'], 0)} |")
            w(f"| Antarctica | Antarctica | {counts.get('ANTARCTICA', 0)} |")
            w("")

    # 5.7 Attributes: every attribute in the design, one table for each concept or link that holds any (lite edition: its own section)
    w("### 5.7 Attributes")
    w("")
    w("Every fact the design keeps about each concept, and about the links between records where a link carries facts of its own. A fact is kept once as a fact. What the pack prints is kept separately as label text, so that a pack that disagrees with the fact can be seen. *Required* says whether the fact must always be given. A fact that is worked out is not typed in; where it cannot be worked out for an entry, it is left blank. A fact with a list of values takes one of that list's values, shown in 5.6.")
    w("")
    type_name = {"TEXT": "Text", "LONGTEXT": "Long text", "DATE": "Date", "FLOAT": "Number", "INTEGER": "Whole number", "BOOLEAN": "Yes or no", "LOOKUP": "One of a list"}
    lk_id = {l["id"]: l for l in lookups}
    owners: list[tuple[str, str, str, list[dict[str, Any]]]] = []
    for s in subjects:
        rows = [a for a in attrs if a["subject_id"] == s["id"]]
        if rows:
            owners.append((s["id"], plain(s["code"]), s["code"], rows))
    for r in verbs:
        rows = [a for a in attrs if a["relationship_id"] == r["id"]]
        if rows:
            owners.append((r["id"], plain(r["code"]) + " (relationship)", r["code"], rows))
    for oid, oname, ocode, rows in owners:
        w(f"#### {oname} ({oid})")
        w("")
        w("| Attribute | What it holds | Type of answer | Required | Serves |")
        w("|---|---|---|---|---|")
        for a in rows:
            short = a["code"][len(ocode):] if a["code"].startswith(ocode) else a["code"]
            if a["lookup_id"]:
                lc = lk_id[a["lookup_id"]]["code"]
                kind = f"One of: {LOOKUP_TITLE.get(lc, plain(lc))}"
            else:
                kind = type_name.get(a["datatype"], a["datatype"])
            defn = re.sub(r" This fact is kept in this one place for [^.]*\.", "", a['definition'])
            w(f"| <a id=\"{a['id'].lower()}\"></a>{a['id']}<br>**{plain(short)}**<br>{a['code']} | {defn} | {kind} | {'Yes' if a['mandatory'] else 'No'} | {' · '.join(link(i) for i in a['data_requirement_ids'])} |")
        w("")

    # Appendix A
    w("## Appendix A — Sources")
    w("")
    w("Every requirement rests on at least one of these. Each title links to the source.")
    w("")
    w("| ID | Source | Organisation | Type | Why it is included | Supports |")
    w("|---|---|---|---|---|---|")
    for s in sources:
        sup = [r["id"] for r in reqs if s["id"] in r["source_ids"]]
        w(f"| {s['id']} | [{s['title']}]({s['url']}) | {s['organisation']} | {SRC_TYPE[s['type']]} | {s['why_included']} | {req_links(sup)} |")
    w("")


    w("")
    return "\n".join(out)


def main(pkg: Path, prev: Path, dest: Path) -> None:
    countries = load(pkg / "country-regions.json")
    cs = build_changeset(pkg, countries)
    (pkg / "dda-changeset.json").write_text(json.dumps(cs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md = render(pkg, prev, cs)
    dest.write_text(md, encoding="utf-8")
    h = hashlib.sha256(md.encode("utf-8")).hexdigest()
    print("changeset ops:", len(cs["operations"]), "| document bytes:", len(md.encode()), "| sha256:", h[:12])


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
