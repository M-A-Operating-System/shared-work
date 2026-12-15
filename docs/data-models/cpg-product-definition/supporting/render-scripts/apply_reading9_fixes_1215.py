"""Ninth reading (15 December 2026): its should-fix findings and cheap minors. JSON first.

E01 limits as a list; E04 identity-change definition; E05 dates, SCA005; E06 nutrition market note; E07 2.5 intro (render);
E09 label item type; E12 added sugars for all markets; E15 repeated GB sentence; E21 TRM020, REQ001, DRQ017; E22 grammar; REQ060 as items.

Usage: python3 apply_reading9_fixes_1215.py <package-dir>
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


def items(data: Any) -> list[dict[str, Any]]:
    return data if isinstance(data, list) else next(v for v in data.values() if isinstance(v, list))


def one(data: Any, ident: str) -> dict[str, Any]:
    hits = [x for x in items(data) if x["id"] == ident and x.get("status") != "withdrawn"]
    assert len(hits) == 1, ident
    return hits[0]


state: dict[str, Any] = load("state")
paras: list[str] = state["summary"].split("\n\n")
idx = [i for i, p in enumerate(paras) if p.startswith("The design has these limits.")]
assert len(idx) == 1
paras[idx[0]] = (
    "The design has these limits.\n"
    "- Supply: it cannot say what is inside a bought-in ingredient beyond what the supplier declares, and it finds every product that uses a recalled ingredient but not which batches.\n"
    "- Shelf life: it holds a shelf life for each ingredient but does not use it to limit the product's, which stays a judgement for the quality manager (assumption SCA027).\n"
    "- Labelling: it does not judge whether a claim meets its condition or misleads, which items a market requires on a pack, or whether a substance reaches the level that needs a statement "
    "(assumptions SCA017, SCA023, SCA024 and SCA026). It holds the authorisation a health claim relies on and does not check it against a register (assumption SCA019).\n"
    "- Markets: it treats the European Union as one market and does not map its member countries, and the United Kingdom as one market with no entry of its own for Northern Ireland (assumptions SCA012 and SCA014).\n"
    "- Identity: a product replaced by two products cannot be recorded with a single successor (assumption SCA021).\n"
    "- Scope: batches, factories and the places inside them down to the shop floor, supplier sites and supply chain detail belong to the CPG Manufacturing and Supply Chain model."
)
state["summary"] = "\n\n".join(paras)
save("state", state)

scope: dict[str, Any] = load("scope")
for a in scope["assumptions"]:
    if a["id"] == "SCA005":
        a["statement"] = sub(a["statement"], "formulations, specifications, supplier authorisations, certifications and shelf lives.",
                             "formulations, specifications, supplier authorisations, certifications, shelf lives, identifiers, allergen and substance entries, nutrition values, markets, channels and pictures. "
                             "The items on a pack and the claims it makes are dated through the market they belong to, so a change to either within a market starts a new period for that market.")
    if a["id"] == "SCA028":
        a["statement"] = sub(a["statement"], "The design does not check that a product has entries only for markets it is listed in.",
                             "The market on a nutrition value is typed as the lists name it and is not checked against the markets in the lists. "
                             "The design does not check that a product has entries only for markets it is listed in.")
for t in scope["terms"]:
    if t["id"] == "TRM016":
        t["meaning"] = sub(t["meaning"], "In the United States, the sugars put into a food during making or packaged as such, within the total sugars. Sugars naturally in the food are not part of them.",
                           "The sugars put into a food during making or packaged as such, within the total sugars. Sugars naturally in the food are not part of them. "
                           "The United States defines them for its nutrition label; the European Union and the United Kingdom use them to decide the wording that names sugars and sweeteners and whether a pack may claim to have none.")
    if t["id"] == "TRM020":
        t["meaning"] = "A statement by another party, held by a product for a stated period, that the product meets a scheme's standard. It can be revoked."
save("scope", scope)

reqs = load("requirements")
r = one(reqs, "REQ001")
r["statement"] = "A product is something the organisation sells, something it buys in order to make another product, or both. The exception is a logical product, which only groups other products and is neither."
r = one(reqs, "REQ060")
r["statement"] = r["statement"].replace("; ", ";<br>• ").replace("it: 'with", "it:<br>• 'with", 1)
save("requirements", reqs)

drq = load("data-requirements")
d = one(drq, "DRQ017")
d["must_record"] = [sub(d["must_record"][0], ", and the period each was in use", "")]
save("data-requirements", drq)

attrs = load("attributes")
a = one(attrs, "ATR045")
a["definition"] = sub(a["definition"], "Which required label item this is.", "Which label item this is.")
a = one(attrs, "ATR117")
a["definition"] = sub(a["definition"], "It is empty for a value used only in working out another.",
                      "It is typed as the market is named in the lists, such as United States, and is not checked against the product's markets. It is empty for a value used only in working out another.")
save("attributes", attrs)

subs_ = load("subjects")
b = one(subs_, "SBJ012")
b["definition"] = sub(b["definition"], "which of the two tests it met where the change was to a recipe, or whether the recipes differ between markets, and why.",
                      "which of the two tests it met where the change was to a recipe, and why, including where the cause was a recipe that differs between markets.")
b = one(subs_, "SBJ022")
b["definition"] = sub(b["definition"], "such as the name the law requires on its pack, how much its pack contains; a product of another industry has none.",
                      "such as the name the law requires on its pack and how much its pack contains. A product of another industry has none.")
save("subjects", subs_)

lks = load("lookups")
for l in items(lks):
    if l["id"] == "LKP001":
        l["definition"] = sub(l["definition"], " The prefix GB means the United Kingdom, Northern Ireland included.", "")
    if l["id"] == "LKP019":
        l["definition"] = sub(l["definition"], "You can rely on it to say which of the two a product is.", "You can rely on it to say whether a product is the grouping or a variant.")
save("lookups", lks)
print("applied")
