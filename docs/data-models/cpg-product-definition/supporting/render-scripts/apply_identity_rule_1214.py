"""When does a change to a product make a different product (14 December 2026).

Defines the rule as business requirements from the GS1 identity rules, carries it into the data
requirement and the identity-change concept, and keeps "variant" for the sellable member of a
logical product and "formulation version" for a dated recipe.

Usage: python3 apply_identity_rule_1214.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, (old, text[:80])
    return text.replace(old, new)


# ---------------------------------------------------------------- sources
sources: list[dict[str, Any]] = load("sources")
have: set[str] = {s["id"] for s in sources}
NEW_SOURCES: list[dict[str, Any]] = [
    {"id": "SRC065", "title": "GTIN decision support tool: declared formulation or functionality", "organisation": "GS1",
     "url": "https://gs1.org/1/gtinrules/en/rule/263/declared-formulation-or-functionality",
     "establishes": "A new GTIN is required for a change to the formulation of a trade item only when the change affects the legally required declared information and the brand owner expects the consumer or supply chain partner to distinguish the difference. Both must be met. Formulation is a list of the ingredients or components used to create a trade item.",
     "why_included": "The identity rule for a change to what goes into a product."},
    {"id": "SRC066", "title": "GTIN Management Standard", "organisation": "GS1", "url": "https://ref.gs1.org/standards/gtin-management",
     "establishes": "Sets the guiding principles for when a trade item needs a new GTIN, defines formulation as a list of the ingredients or components used to create a trade item, and says a change needs a new GTIN only where at least one guiding principle applies.",
     "why_included": "The standard that the identity rules come from."},
    {"id": "SRC067", "title": "GTIN decision support tool: trade item supplied in new size", "organisation": "GS1",
     "url": "https://www.gs1.org/1/gtinrules/en/rule/139/trade-item-supplied-in-new-size",
     "establishes": "Different sized trade items must have different GTINs.",
     "why_included": "The identity rule for a change of size."},
    {"id": "SRC068", "title": "GTIN decision support tool: specifications vary within parameters", "organisation": "GS1",
     "url": "https://www.gs1.org/1/gtinrules/en/rule/144/specifications-vary-within-parameters",
     "establishes": "No new GTIN is required where the trade item still falls within the specification defined for trading purposes by the party assigning the GTIN.",
     "why_included": "Why a change within limits the business has set is still the same product."},
]
for n in NEW_SOURCES:
    assert n["id"] not in have
    sources.append({**n, "retrieved": "2026-12-14", "scope_ids": ["SCI001"], "type": "standard", "status": "active", "withdrawn_reason": None, "applies": "Global GS1 rules"})
save("sources", sources)

# ---------------------------------------------------------------- requirements
reqs: list[dict[str, Any]] = load("requirements")
by_req: dict[str, dict[str, Any]] = {r["id"]: r for r in reqs}
assert "REQ052" not in by_req and "REQ053" not in by_req
by_req["REQ009"]["statement"] = ("A change to the recipe makes a different product only when both of these are true: the change alters what the law requires the pack to declare, "
                                 "and the business expects its customers or shoppers to tell the difference. A small change that alters neither, such as a little less salt, is the same product.")
by_req["REQ009"]["source_ids"] = ["SRC065", "SRC066", "SRC001", "SRC002"]
by_req["REQ010"]["statement"] = ("A change to the recipe that does not make a different product is a new version of what goes into the same product, applying from a stated date. "
                                 "The product keeps its identity and its history.")
by_req["REQ010"]["source_ids"] = ["SRC001", "SRC066", "SRC068"]
by_req["REQ035"]["statement"] = ("Variants of one product, which differ only in size, format or pack count, are grouped under a single logical product that is never sold itself. "
                                 "Each variant is identified, formulated and labelled in its own right.")
reqs.append({"id": "REQ052", "category": "Identity", "owner": "Regulatory lead", "subgroup_id": None, "satisfied_by": "model", "status": "active", "withdrawn_reason": None,
             "statement": "A change to the declared net content, the size, the number of units in the pack or a certification mark that matters to the buyer makes a different product, whatever the recipe.",
             "source_ids": ["SRC060", "SRC067", "SRC001", "SRC002"]})
reqs.append({"id": "REQ053", "category": "Identity", "owner": "Regulatory lead", "subgroup_id": None, "satisfied_by": "model", "status": "active", "withdrawn_reason": None,
             "statement": "Whether customers are expected to notice a change is the business's own decision, so each decision on whether a change made a different product is recorded with its reason.",
             "source_ids": ["SRC065", "SRC068"]})
save("requirements", reqs)

# ---------------------------------------------------------------- data requirement
drqs: list[dict[str, Any]] = load("data-requirements")
d6: dict[str, Any] = next(d for d in drqs if d["id"] == "DRQ006")
d6["business_requirement_ids"] = ["REQ008", "REQ009", "REQ010", "REQ035", "REQ052", "REQ053"]
d6["must_record"] = ["Each size, format and pack count as its own product, linked to its family, with what makes it differ",
                     "Each change to a product, whether it made a different product or a new version of the same one",
                     "For each change, whether it altered what the pack must declare, whether customers were expected to notice, and the reason"]
d6["must_answer"] = ["Which packs of this product exist, and did this change make a different product?",
                     "Why was this change treated as a different product, or as the same one?"]
for d in drqs:
    if d["id"] == "DRQ019":
        d["must_answer"] = [q.replace("sold as versions of this logical product", "sold as variants of this logical product") for q in d["must_answer"]]
    if d["id"] == "DRQ032":
        d["must_record"] = [q.replace("or a version that can be sold", "or a variant that can be sold") for q in d["must_record"]]
        d["must_answer"] = [q.replace("which are versions that can be sold", "which are variants that can be sold") for q in d["must_answer"]]
save("data-requirements", drqs)

# ---------------------------------------------------------------- attributes
attrs: list[dict[str, Any]] = load("attributes")
ids: set[str] = {a["id"] for a in attrs}
assert "ATR100" not in ids and "ATR101" not in ids
a63: dict[str, Any] = next(a for a in attrs if a["id"] == "ATR063")
a63["definition"] = ("Whether the change made a different product, rather than a new version of what goes into the same one. A recipe change makes a different product only when it altered what the pack must declare and customers were expected to notice; a change of net content, size, pack count or certification mark always does. "
                     "This fact is kept in this one place for a change to a product.")
a63["evidence_source_ids"] = ["SRC001", "SRC002", "SRC065", "SRC060", "SRC067"]
for a in attrs:
    if a["id"] == "ATR098":
        a["definition"] = sub(a["definition"], "a version of a logical product that can be sold", "a variant of a logical product that can be sold")
        if "The groupings and the versions" in json.dumps(a):
            for k, v in list(a.items()):
                if isinstance(v, str) and "The groupings and the versions" in v:
                    a[k] = v.replace("The groupings and the versions", "The groupings and the variants")
TEMPLATE: dict[str, Any] = {k: v for k, v in a63.items() if k not in ("id", "code", "definition", "evidence_source_ids")}
attrs.append({**TEMPLATE, "id": "ATR100", "code": "ProductIdentityChangesAlteredDeclaredInformation",
              "definition": "Whether the change altered what the law requires the pack to declare, such as the ingredients, the allergens or the nutrition. It is the first of the two tests for a recipe change and is not the decision itself, which is recorded separately. This fact is kept in this one place for a change to a product.",
              "evidence_source_ids": ["SRC065", "SRC066", "SRC001"], "reuse_search": "The parent is new to DDA, so it holds no attributes yet. No other attribute in this model holds this fact."})
attrs.append({**TEMPLATE, "id": "ATR101", "code": "ProductIdentityChangesCustomersExpectedToNotice",
              "definition": "Whether the business expected its customers or shoppers to tell the difference after the change. It is the second of the two tests for a recipe change, and the business decides it. This fact is kept in this one place for a change to a product.",
              "evidence_source_ids": ["SRC065", "SRC068", "SRC001"], "reuse_search": "The parent is new to DDA, so it holds no attributes yet. No other attribute in this model holds this fact."})
save("attributes", attrs)

# ---------------------------------------------------------------- subjects, roles, verbs, lookups, scope
subs: list[dict[str, Any]] = load("subjects")
for s in subs:
    if s["id"] == "SBJ012":
        s["definition"] = sub(s["definition"], "whether the change made a different product or only a new version of what goes in, and why.",
                              "whether the change made a different product or only a new formulation version of the same one, which of the two tests for a recipe change it met, and why.")
        s["definition"] = sub(s["definition"], "It is not the new version itself, which is a formulation version,", "It is not the new formulation version itself, which is kept with the formulation,")
        s["evidence_source_ids"] = ["SRC001", "SRC002", "SRC065", "SRC060", "SRC067"]
save("subjects", subs)

roles: list[dict[str, Any]] = load("roles")
for r in roles:
    if r["id"] == "ROL004":
        r["definition"] = sub(r["definition"], "It holds what the versions share", "It holds what its variants share")
save("roles", roles)

verbs: list[dict[str, Any]] = load("verbs")
for v in verbs:
    if v["id"] == "REL002":
        v["definition"] = sub(v["definition"], "what the versions share", "what the variants share")
save("verbs", verbs)

lks: list[dict[str, Any]] = load("lookups")
for l in lks:
    if l["id"] == "LKP019":
        l["definition"] = sub(l["definition"], "and a version that can be sold", "and a variant that can be sold")
        l["definition"] = sub(l["definition"], "nor the link from a version to its grouping", "nor the link from a variant to its grouping")
        for v in l["values"]:
            if v["code"] == "LOGICAL":
                v["definition"] = sub(v["definition"], "what the versions share", "what its variants share")
            if v["code"] == "LOCAL":
                v["definition"] = sub(v["definition"], "A version of a logical product", "A variant of a logical product")
        for k, v in list(l.items()):
            if isinstance(v, str) and "or a version that can be sold" in v:
                l[k] = v.replace("or a version that can be sold", "or a variant that can be sold")
save("lookups", lks)

scope: dict[str, Any] = load("scope")
scope["business"] = sub(scope["business"], "its variants (the sizes, packs and recipes that are sold)", "its variants (the sizes, formats and pack counts that are sold)")
for a in scope["in_scope"]:
    if a["id"] == "SCI001":
        a["statement"] = sub(a["statement"], "its variants (sizes, packs and recipes)", "its variants (sizes, formats and pack counts)")
for a in scope["assumptions"]:
    if a["id"] == "SCA010":
        a["statement"] = sub(a["statement"], "Each version of a product is a product in its own right.", "Each variant of a product is a product in its own right.")
save("scope", scope)

# ---------------------------------------------------------------- state: exception, decision, scenarios, summary
state: dict[str, Any] = load("state")
for e in state["exceptions"]:
    if e["id"] == "EXC001":
        e["justification"] = sub(e["justification"],
                                 "An external identity rule makes a change to the declared ingredients, the net quantity, a certification mark or the pack count a different product (requirement REQ009).",
                                 "External identity rules make a recipe change a different product when it alters what the pack must declare and customers are expected to notice, and make a change of net content, size, pack count or certification mark a different product whatever the recipe (requirements REQ009 and REQ052).")
        e["artefact_ids"] = ["REQ009", "REQ052", "SBJ012", "REL002"]
        e["route_back"] = sub(e["route_back"], "Restating REQ009 so that such a change is a new version", "Restating REQ009 and REQ052 so that such a change is a new version")
for d in state["decisions"]:
    if d["id"] == "DEC006":
        d["question"] = d["question"].replace("is a version of a logical product", "is a variant of a logical product").replace("only one version", "only one variant")
for sc in state["scenarios"]:
    sc["question"] = sc["question"].replace("sold as versions of this logical product", "sold as variants of this logical product").replace("which are the versions that can be sold", "which are the variants that can be sold")
n: int = max(int(s["id"][3:]) for s in state["scenarios"]) + 1
state["scenarios"].append({"id": f"SCN{n:03d}", "question": "Why was this change treated as a different product, or as the same one?", "data_requirement_ids": ["DRQ006"], "kind": "designed", "as_at": "as-at",
                           "path": ["SBJ001", "SBJ012", "ATR062", "ATR063", "ATR100", "ATR101", "ATR064"], "result": "pass", "reason": ""})
summ: str = state["summary"]
summ = sub(summ, "Each size, pack and recipe is a product in its own right, with its own identifiers, formulation, allergens and label.",
           "Each size, format and pack count is a product in its own right, with its own identifiers, formulation, allergens and label. A recipe change makes a different product only where it changes what the pack must declare and the business expects its customers to notice; any other recipe change is a new formulation version of the same product, and a change of net content, size, pack count or certification mark always makes a different product.")
summ = sub(summ, "groups the versions that belong together", "groups the variants that belong together")
summ = sub(summ, "where there are versions to group, and a product with no versions is simply a product", "where there are variants to group, and a product with no variants is simply a product")
summ = sub(summ, "a version that can be sold", "a variant that can be sold")
state["summary"] = summ
save("state", state)
print("identity rule applied; new scenario", f"SCN{n:03d}")
