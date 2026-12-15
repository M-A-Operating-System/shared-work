"""Eighth independent reading (15 December 2026): the blocking finding and the findings about the substances concept. JSON first.

F01 amounts are held only for added sugars; F02 where the wording of a statement is held; F03 only an allergen is possibly present;
F04 what a logical product holds; F05 the summary no longer says the statement is derived; F10 the concept definition in short sentences;
F12 a scope item for the substances and their statements; F14 the United Kingdom's regulation.

Usage: python3 apply_reading8_1215.py <package-dir>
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
    assert text.count(old) == 1, f"expected exactly one match for: {old[:90]!r} (found {text.count(old)})"
    return text.replace(old, new)


def by_id(items: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {i["id"]: i for i in items}


# ---- scope: F01 assumption, F04 logical product term, F12 scope item, TRM025 wording
scope: dict[str, Any] = load("scope")
for a in scope["assumptions"]:
    if a["id"] == "SCA024":
        a["statement"] = ("Whether the sugars an ingredient brings count as added sugars, for a given finished product, is judged by the regulatory lead from the United States rule. "
                          "The same holds for whether a substance reaches the level that needs a statement, such as polyols above a tenth or caffeine above 150 mg/l. "
                          "The design holds each judgement as an entry for the substance on the product or ingredient. It holds an amount only for added sugars, as a nutrition value, and does not work out any of the judgements.")
for t in scope["terms"]:
    if t["id"] == "TRM007":
        t["meaning"] = sub(t["meaning"], "It holds nothing of its own beyond its name and identifiers,", "It holds only its name, its identifiers and its kind,")
    if t["id"] == "TRM025":
        t["meaning"] = sub(t["meaning"], "and the statement the pack carries follows from it.", "and the wording the pack carries is given in the meaning of its list value.")
scope["in_scope"].append({"id": "SCI018", "statement": "What a pack must say because of what is in the food, such as a sweetener, aspartame, caffeine or added sugars, and the allergens and other substances that bring each statement"})
save("scope", scope)

sources: list[dict[str, Any]] = load("sources")
S = by_id(sources)
for sid in ("SRC075", "SRC076", "SRC077", "SRC078"):
    S[sid]["scope_ids"] = sorted(set(S[sid]["scope_ids"] + ["SCI018"]))
save("sources", sources)

# ---- roles (F04)
roles: list[dict[str, Any]] = load("roles")
for r in roles:
    if r["id"] == "ROL004":
        r["definition"] = sub(r["definition"], "It holds nothing of its own beyond its name and identifiers,", "It holds only its name, its identifiers and its kind,")
save("roles", roles)

# ---- requirements (F14)
reqs: list[dict[str, Any]] = load("requirements")
for r in reqs:
    if r["id"] == "REQ054":
        r["statement"] = sub(r["statement"], "The United Kingdom keeps the same regulation in its own law.",
                             "Great Britain keeps the substance of the same regulation in its own retained law, and Northern Ireland applies it directly.")
save("requirements", reqs)

# ---- data requirements (F02, F03)
drqs: list[dict[str, Any]] = load("data-requirements")
D = by_id(drqs)
d = D["DRQ034"]
d["must_record"] = [
    "Each substance other than an allergen that a market asks to be flagged, such as added sugars, a sweetener, aspartame, liquorice, caffeine or plant sterols, for each product and ingredient in each market. Only an allergen can be recorded as possibly present; any other substance is recorded as contained",
    "For each such substance in a market, the wording the market requires because of it, given in the meaning of its list value",
]
d["prevent_how"][1] = "The wording is given once in the meaning of the value in the list of substances, not typed for each product."
save("data-requirements", drqs)

# ---- subjects (F10)
subs: list[dict[str, Any]] = load("subjects")
for s in subs:
    if s["id"] == "SBJ005":
        s["definition"] = (
            "There is one of these for each allergen, or other substance a market asks to be flagged, that a product or ingredient has in a market, either because it contains it or because it may be present. "
            "The allergen or substance is a value from the list for that market, so a product sold in two markets has an entry for each, and an ingredient has one for each market list it is used under. "
            "Allergens are the first kind. The others are added sugars, sweeteners, aspartame, polyols, liquorice, caffeine, plant sterols and the gas a pack is filled with. "
            "You can rely on it to say which allergens and substances a product has, whether each is contained or only may be present, whether it comes from an ingredient, and whether it is known only from a supplier's word. "
            "People enter the entries, with a reason where they have one. Whether an entry comes from an ingredient is worked out from what the ingredients carry and is never typed in, so one that a product's entries leave off can be seen. "
            "The wording a market requires because of a substance is given in the meaning of its list value, and is read from there by the person completing the label. "
            "It is not the production line or the factory that cross-contact arises in, which belong to the manufacturing model.")
save("subjects", subs)

# ---- attributes (F03)
attrs: list[dict[str, Any]] = load("attributes")
for a in attrs:
    if a["id"] == "ATR093":
        a["definition"] = sub(a["definition"], "This fact is kept in this one place for an allergen or substance entry.",
                              "Only an allergen can be only possibly present; every other substance is contained. This fact is kept in this one place for an allergen or substance entry.")
save("attributes", attrs)

# ---- lists (F02, F03, F04)
lks: list[dict[str, Any]] = load("lookups")
for l in lks:
    if l["id"] == "LKP001":
        l["definition"] = sub(l["definition"], "A substance that is not an allergen carries in its definition the statement the market requires because it is present. ",
                              "The meaning of each other substance gives the wording the market requires because it is present. Added sugars carry none of their own: they decide the wording of other substances and whether a pack may claim to have none. ")
    if l["id"] == "LKP018":
        l["definition"] = sub(l["definition"], "It is not the reason, which is the explanation held with the entry.",
                              "Only an allergen can be only possibly present, and only a contained entry brings a statement. It is not the reason, which is the explanation held with the entry.")
    if l["id"] == "LKP019":
        for v in l["values"]:
            if "It holds what its variants share and is never made, bought or sold." in v["definition"]:
                v["definition"] = v["definition"].replace("It holds what its variants share and is never made, bought or sold.", "It holds only its name, its identifiers and its kind, and is never made, bought or sold.")
save("lookups", lks)

# ---- state: summary and the test case question (F05)
st: dict[str, Any] = load("state")
st["summary"] = sub(st["summary"], "and the statement a pack must carry follows from them.",
                    "and the wording the market requires for each substance is given with it, for the person completing the label to read.")
save("state", st)
print("applied: reading 8")
