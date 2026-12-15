"""Support health claims and reduction of disease risk claims in ProductClaims (29 November 2026).

Usage: python3 apply_health_claims.py <package-dir>

Decision D-3: health claims are in scope. The claims concept already holds nutrition content and comparative claims with
a type, so the type list gains HEALTH and RISK_REDUCTION and the claim gains the authorisation it relies on.
New: SRC050-SRC055, REQ048-REQ051, DRQ033, SCI013, SCA019, SCA020, ATR099, SCN044. Reworded: LKP006, SBJ008, ATR048, ATR051.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG = Path(sys.argv[1])
Row = dict[str, Any]
DATE = "2026-11-29"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def swap(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, old[:60]
    return text.replace(old, new)


# ------------------------------------------------------------------ scope
scope: Row = load("scope")
assert not any(i["id"] == "SCI013" for i in scope["in_scope"])
scope["in_scope"].append({"id": "SCI013", "statement": ("The kinds of claim a pack can make, nutrition content, comparison, health and reduction of disease risk, "
                                                       "and the authorisation a health claim relies on")})
scope["assumptions"] += [
    {"id": "SCA019", "statement": ("Whether a health claim has the authorisation it needs is judged by the person responsible for the claim. "
                                   "The design holds a reference to the authorisation and does not check it against a register. "
                                   "The register that authorises a claim in Northern Ireland has not been read, and the reference is held whichever register it is.")},
    {"id": "SCA020", "statement": ("The design treats the claim the United States calls a structure/function claim as a health claim, and the claim it calls a health claim "
                                   "as a reduction of disease risk claim, because each says what its counterpart in the European Union and the United Kingdom says.")},
]
save("scope", scope)

# ------------------------------------------------------------------ sources
def src(n: int, title: str, org: str, url: str, establishes: str, why: str, applies: str, scopes: list[str]) -> Row:
    return {"id": f"SRC{n:03d}", "title": title, "organisation": org, "url": url, "retrieved": DATE, "scope_ids": scopes, "type": "regulatory",
            "establishes": establishes, "why_included": why, "status": "active", "withdrawn_reason": None, "applies": applies}


sources: list[Row] = load("sources")
assert not any(s["id"] == "SRC050" for s in sources)
S2 = ["SCI004", "SCI013"]
sources += [
    src(50, "Regulation (EC) No 1924/2006, Article 2: definitions", "UK Government (legislation.gov.uk)", "https://legislation.gov.uk/eur/2006/1924/article/2/data.htm",
        ("A nutrition claim says a food has beneficial nutritional properties through its energy or its nutrients. A health claim says a relationship exists between "
         "a food, or one of its constituents, and health. A reduction of disease risk claim is a health claim that says the food significantly reduces a risk factor "
         "in the development of a human disease."),
        "What each of the three kinds of claim means.", "European Union and United Kingdom", S2),
    src(51, "Regulation (EC) No 1924/2006, Chapter IV: health claims", "UK Government (legislation.gov.uk)", "https://www.legislation.gov.uk/eur/2006/1924/chapter/IV",
        ("Health claims are prohibited unless they are authorised and on the authorised list. A health claim must be accompanied by a statement on a varied, balanced diet "
         "and a healthy lifestyle, the amount and pattern of consumption needed, a note to those who should avoid the food where relevant, and a warning where excess "
         "could be a risk. A reduction of disease risk claim must also say that the disease has several risk factors."),
        "The authorisation a health claim needs, and what must accompany it.", "European Union and United Kingdom", S2),
    src(52, "Nutrition and health claims from 1 January 2021", "Department of Health and Social Care", 
        "https://www.gov.uk/government/publications/nutrition-and-health-claims-from-1-january-2021",
        ("In Great Britain only claims authorised on the Great Britain nutrition and health claims register may be used, and a separate annex lists "
         "health claims authorised on proprietary data."),
        "Where the authorisation for a claim in Great Britain is held.", "Great Britain", S2),
    src(53, "Label Claims for Food & Dietary Supplements", "US Food and Drug Administration",
        "https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/label-claims-food-dietary-supplements",
        "FDA describes three categories of claim defined by statute or regulation: health claims, nutrient content claims and structure/function claims.",
        "The kinds of claim a pack can make in the United States.", "United States", S2),
    src(54, "Structure/Function Claims", "US Food and Drug Administration", "https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/structurefunction-claims",
        ("A structure/function claim says how a nutrient or dietary ingredient affects the normal structure or function of the body and cannot be a claim about a disease. "
         "For a dietary supplement the maker must tell FDA of the claim within 30 days of marketing; for a conventional food FDA requires no notification."),
        "What a structure/function claim is and when FDA must be told of it.", "United States", S2),
    src(55, "Authorized Health Claims That Meet the Significant Scientific Agreement (SSA) Standard", "US Food and Drug Administration",
        "https://www.fda.gov/food/food-labeling-nutrition/authorized-health-claims-meet-significant-scientific-agreement-ssa-standard",
        ("An authorised health claim says a food or food component may reduce the risk of a disease or health-related condition. FDA allows it only where there is significant "
         "scientific agreement, and the authorised claims are listed in 21 CFR 101.72 to 101.83."),
        "That a United States health claim needs FDA authorisation.", "United States", S2),
]
save("sources", sources)

# ------------------------------------------------------------------ requirements and data requirement
reqs: list[Row] = load("requirements")
assert not any(r["id"] == "REQ048" for r in reqs)
def req(n: int, statement: str, sids: list[str]) -> Row:
    return {"id": f"REQ{n:03d}", "category": "Declaration", "statement": statement, "owner": "Regulatory lead", "subgroup_id": None,
            "satisfied_by": "model", "source_ids": sids, "status": "active", "withdrawn_reason": None}
reqs += [
    req(48, "A claim is of one of three kinds: about the nutrition of the food, about a relationship between the food and health, or about reducing the risk of a disease. "
            "The kind decides what the claim must meet.", ["SRC050", "SRC053"]),
    req(49, "In the European Union and the United Kingdom a health claim may only be made where it is authorised and on the register of authorised claims, "
            "and under the conditions of that authorisation.", ["SRC051", "SRC052"]),
    req(50, "In the United States a claim that a food may reduce the risk of a disease must be authorised by FDA. A claim about how a nutrient affects the structure or "
            "function of the body is not authorised in advance and cannot be a claim about a disease.", ["SRC054", "SRC055"]),
    req(51, "A health claim must be accompanied by statements: the value of a varied diet and healthy lifestyle, the amount and pattern of consumption needed, "
            "a note to those who should avoid the food, and a warning where excess could be a risk. A claim of reduced disease risk must also say that the disease has several risk factors.",
        ["SRC051"]),
]
save("requirements", reqs)

drqs: list[Row] = load("data-requirements")
assert not any(d["id"] == "DRQ033" for d in drqs)
drqs.append({"id": "DRQ033", "business_requirement_ids": ["REQ048", "REQ049", "REQ050", "REQ051"],
             "must_record": ["The kind of each claim: nutrition content, comparison, health or reduction of disease risk",
                             "For a health claim, the authorisation it relies on and the statements that must accompany it"],
             "must_answer": ["Which health claims does this pack make, and what authorisation does each rely on?"],
             "temporality": "as-at", "must_prevent": [], "status": "active", "withdrawn_reason": None, "prevent_how": [], "prevent_resolution": []})
save("data-requirements", drqs)

# ------------------------------------------------------------------ lookup
lookups: list[Row] = load("lookups")
for l in lookups:
    if l["id"] == "LKP006":
        l["definition"] = ("The four kinds of claim a pack can make, which decide the conditions it must meet: a claim about what the food contains, a claim that compares it with "
                           "another product, a claim of a relationship to health, and a claim of a lower risk of disease. You can rely on it to say which kind a claim is. "
                           "It is not the nutrient a claim is about or the authorisation it relies on, which the claim holds separately.")
        l["values"] += [
            {"code": "HEALTH", "name": "Health claim",
             "definition": ("Says a food, or something in it, has a relationship to health, such as that calcium helps maintain normal bones. "
                            "It rests on an authorisation and on conditions of use. The United States calls this a structure/function claim.")},
            {"code": "RISK_REDUCTION", "name": "Reduction of disease risk claim",
             "definition": ("Says a food, or something in it, reduces the risk of a disease. It rests on its own authorisation and must say that the disease has several risk factors. "
                            "The United States calls this a health claim.")},
        ]
        l["data_requirement_ids"] = ["DRQ010", "DRQ033"]
        l["evidence_source_ids"] = ["SRC013", "SRC014", "SRC050", "SRC051", "SRC053"]
save("lookups", lookups)

# ------------------------------------------------------------------ concept and attributes
subjects: list[Row] = load("subjects")
for s in subjects:
    if s["id"] == "SBJ008":
        s["definition"] = swap(s["definition"],
                               "You can rely on it for the wording, the nutrient it is about where it is about one, and the condition it rests on.",
                               "You can rely on it for the kind of claim, the wording, the nutrient it is about where it is about one, the condition it rests on, "
                               "and the authorisation it relies on where one is needed.")
        s["data_requirement_ids"] = ["DRQ010", "DRQ033"]
        s["evidence_source_ids"] = s["evidence_source_ids"] + ["SRC050", "SRC051"]
save("subjects", subjects)

attrs: list[Row] = load("attributes")
assert not any(a["id"] == "ATR099" for a in attrs)
for a in attrs:
    if a["id"] == "ATR048":
        a["definition"] = swap(a["definition"], "a content claim or a comparison.", "a content claim, a comparison, a health claim or a reduction of disease risk claim.")
        a["data_requirement_ids"] = ["DRQ010", "DRQ033"]
        a["evidence_source_ids"] = a["evidence_source_ids"] + ["SRC050", "SRC053"]
    if a["id"] == "ATR051":
        a["definition"] = swap(a["definition"], "in a serving.", "in a serving, or, for a health claim, its conditions of use and the statements that must accompany it.")
        a["data_requirement_ids"] = ["DRQ010", "DRQ033"]
        a["evidence_source_ids"] = a["evidence_source_ids"] + ["SRC051"]
attrs.append({
    "id": "ATR099", "subject_id": "SBJ008", "relationship_id": None, "code": "ProductClaimsAuthorisation",
    "definition": ("The authorisation the claim relies on where one is needed: its entry on the register of authorised claims, the regulation under which FDA authorises it, "
                   "or the notice given to FDA. This fact is kept in this one place for a claim."),
    "datatype": "TEXT", "lookup_id": None, "nature": "observed", "derived_from": [], "temporality": "as-at",
    "mandatory": False, "critical": True, "classification": "PUBLIC", "dda_action": "create", "dda_id": None,
    "reuse_search": ("The parent is new to DDA, so it holds no attributes yet. The authorisation is a fact about the claim, not about a nutrition value or a product, "
                     "and no other attribute in this model holds it."),
    "data_requirement_ids": ["DRQ033"], "evidence_source_ids": ["SRC051", "SRC052", "SRC054", "SRC055"],
    "status": "active", "withdrawn_reason": None,
})
save("attributes", attrs)

# ------------------------------------------------------------------ state
state: Row = load("state")
assert not any(s["id"] == "SCN044" for s in state["scenarios"])
state["scenarios"].append({"id": "SCN044", "question": "Which health claims does this pack make, and what authorisation does each rely on?",
                           "data_requirement_ids": ["DRQ033"], "kind": "designed", "as_at": "as-at",
                           "path": ["SBJ019", "SBJ008", "ATR048", "ATR051", "ATR099"], "result": "pass", "reason": ""})
last = state["minimality"][-1]
state["minimality"].append({"pass": 56, "counts": {**last["counts"], "attributes": last["counts"]["attributes"] + 1},
                            "merged": [], "withdrawn": [], "growth_justified_by": ["DRQ033"]})
state["pass"] = 56
save("state", state)
print("health claims applied")
