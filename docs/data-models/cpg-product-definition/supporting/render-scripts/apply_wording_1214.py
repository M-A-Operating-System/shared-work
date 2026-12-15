"""Wording-only fixes from the independent reading of 14 December 2026.

Usage: python3 apply_wording_1214.py <package-dir>
Covers F01, F06 (in the cover text, in static-source.md), F07, F08, F10 (ROL002 wording), F13, F16 (source notes),
F18, F21, F23, F29, F30, and the plain-wording parts of F17, F18, F19, F32, F33.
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
    assert text.count(old) == 1, old
    return text.replace(old, new)


# --- requirements: F01
reqs: list[dict[str, Any]] = load("requirements")
for r in reqs:
    if r["id"] == "REQ048":
        r["statement"] = ("In law a claim is one of three kinds: about the nutrition of the food, about a relationship between the food and health, "
                          "or about reducing the risk of a disease. A comparison with another food is a nutrition claim that must name what it is compared with, "
                          "so the design keeps it as a kind of its own. The kind decides what the claim must meet.")
    if "SRC062" in r["source_ids"]:
        r["source_ids"] = [("SRC042" if s == "SRC062" else s) for s in r["source_ids"]]
        r["source_ids"] = list(dict.fromkeys(r["source_ids"]))
save("requirements", reqs)

# --- sources: F01 note, F29 merge, F16 notes
src: list[dict[str, Any]] = load("sources")
NOTES: dict[str, str] = {
    "SRC050": "What each of the three kinds of claim means in law. A comparison is a form of nutrition claim.",
    "SRC042": "Why the business named on a pack depends on the market, and that a business must carry a change to an ingredient through to its label.",
    "SRC021": "Quotes the supplier-notification clause of an audit standard as discussed in a practitioner forum. It adds how the clause is applied in practice.",
    "SRC024": "Industry guidance that a shelf life belongs to ingredients and part-made goods as well as to what is sold.",
    "SRC026": "Ties supplier authorisation to specifications, certificates of analysis and authenticity controls. It is a consultancy's summary of the standard, not the standard itself.",
}
for s in src:
    if s["id"] in NOTES:
        s["why_included"] = NOTES[s["id"]]
    if s["id"] == "SRC062":
        s["status"] = "withdrawn"
        s["withdrawn_reason"] = "Duplicate of SRC042: the same article at the same address. Its citations are moved to SRC042."
save("sources", src)
for name in ("data-requirements", "subjects", "roles", "verbs", "attributes", "lookups", "scope"):
    rows = load(name)
    text = json.dumps(rows)
    if "SRC062" in text:
        def fix(o: Any) -> Any:
            if isinstance(o, list):
                out = [("SRC042" if x == "SRC062" else fix(x)) for x in o]
                return list(dict.fromkeys(out)) if all(isinstance(x, str) for x in out) else out
            if isinstance(o, dict):
                return {k: fix(v) for k, v in o.items()}
            return o
        save(name, fix(rows))

# --- roles: F10 wording, F21
roles: list[dict[str, Any]] = load("roles")
for r in roles:
    if r["id"] == "ROL002":
        r["definition"] = sub(r["definition"], "It is not a Made Product,",
                              "Packaging that goes into a product counts as an Ingredient here, though it has no place in the declared list of ingredients. It is not a Made Product,")
    if r["id"] == "ROL014":
        r["definition"] = sub(r["definition"], "An organisation is a Responsible Business while it markets a product under its own name and address. It is the business the pack names as answerable.",
                              "An organisation is a Responsible Business while the pack names it as answerable for the product: the business the product is marketed under or, where that business is not established in the market, the importer.")
save("roles", roles)

# --- lookups: F13, F30, F18
lk: list[dict[str, Any]] = load("lookups")
for l in lk:
    if l["id"] == "LKP006":
        l["definition"] = sub(l["definition"], "You can rely on it to say which kind a claim is.",
                              "The names differ between markets: the European Union and the United Kingdom call the second and third kinds a health claim and a reduction of disease risk claim, and the United States calls them a structure/function claim and a health claim. You can rely on it to say which kind a claim is.")
        for v in l["values"]:
            if v["code"] == "HEALTH":
                v["definition"] = ("Says a food, or something in it, has a relationship to health, such as that calcium helps maintain normal bones. "
                                   "In the European Union and the United Kingdom it must be authorised in advance, and the authorisation and its conditions of use apply. "
                                   "In the United States it is not authorised in advance and FDA is notified of it. The United States calls this a structure/function claim.")
    for v in l["values"]:
        if v.get("name") == "Nuts (EU)":
            v["name"] = "Tree nuts (EU)"
        if v.get("name") == "Eggs (GB)":
            v["name"] = "Egg (GB)"
        if "Khorasan" in v.get("definition", ""):
            v["definition"] = v["definition"].replace("Khorasan", "khorasan")
        if v.get("code") == "GB-SULPHITES":
            v["definition"] = sub(v["definition"], "Declared where above ten parts per million.", "Declared when present at more than 10 mg/kg or 10 mg/L.")
    if "is found from the formulations" in json.dumps(l):
        l["definition"] = l["definition"].replace("is found from the formulations", "is identified from the formulations")
save("lookups", lk)

attrs: list[dict[str, Any]] = load("attributes")
for a in attrs:
    a["definition"] = a["definition"].replace("is found from the formulations", "is identified from the formulations")
save("attributes", attrs)

subs: list[dict[str, Any]] = load("subjects")
for s in subs:
    for k, v in list(s.items()):
        if isinstance(v, str) and "hang from" in v:
            s[k] = v.replace("hang from", "belong to")
save("subjects", subs)

# --- scope: F18, F32, F19
scope: dict[str, Any] = load("scope")
for a in scope["assumptions"]:
    if a["id"] == "SCA008":
        a["statement"] = sub(a["statement"], " The design holds a market as a value in its lists, so it extends to any other country or wider region without a change of structure. No other market is included here by choice.", "")
for a in scope["in_scope"]:
    if a["id"] == "SCI012":
        a["statement"] = sub(a["statement"], "The core product, and the hierarchy of what goes into what:", "The product itself, and what goes into what:")
for a in scope["out_of_scope"]:
    if a["id"] == "SCO011":
        a["statement"] = sub(a["statement"], " (DMA000000910)", "")
save("scope", scope)

# --- data requirements: F18, F33
drq: list[dict[str, Any]] = load("data-requirements")
for d in drq:
    if d["id"] == "DRQ001":
        d["prevent_how"][0] = "A product cannot be listed as an ingredient of itself, directly or through other products, because the link between a product and what it is made from cannot loop back on itself."
save("data-requirements", drq)

# --- state summary: F07, F08, F18
state: dict[str, Any] = load("state")
paras: list[str] = state["summary"].split("\n\n")
assert len(paras) == 3 and paras[2].startswith("The design has four stated limits.")
paras[2] = ("The design has these limits. It cannot say what is inside a bought-in ingredient beyond what the supplier declares. "
            "It finds every product that uses a recalled ingredient but not which batches. "
            "It does not work a product's shelf life out from the shelf lives of its ingredients, because the rule depends on processing, which the sources do not describe. "
            "It holds the authorisation a health claim relies on and does not check it against a register. "
            "It treats the European Union as one market and does not map its member countries, and it treats the United Kingdom as one market with no entry of its own for Northern Ireland (assumptions SCA012 and SCA014). "
            "Batches, factories and the places inside them down to the shop floor, supplier sites and supply chain detail belong to the proposed CPG Manufacturing and Supply Chain model.")
state["summary"] = "\n\n".join(paras).replace("hang from that listing", "belong to that listing").replace("is found from the formulations it appears in", "is identified from the formulations it appears in")
save("state", state)
print("wording fixes applied")
