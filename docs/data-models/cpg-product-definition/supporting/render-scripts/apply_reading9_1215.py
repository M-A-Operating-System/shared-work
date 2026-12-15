"""Ninth round (15 December 2026): fixes for the remaining should-fix and minor findings of the eighth reading. JSON first.

F06 summary names what else the design holds and its limits; F07 present-tense design facts in place of load wording;
F08 approval wording out of the design, open points kept; F09 REQ058 reason and the consequence of a no (SCQ006);
F11 how the market is held (SCA028); F13 each rule marked Built in or Kept by people; F15 ingredient identified two ways;
F17 wording; F19 two source descriptions; F20 owners of what is left out; F21 unit mechanisms; F22 REQ032;
F23 revocation of a certification; F25 the United Kingdom's substances mirror the Union's; F26 filler clauses; F27 batch number;
F28 identifiers overclaim; F18 abbreviations (static source, handled in render files).

Usage: python3 apply_reading9_1215.py <package-dir>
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


# ---------------------------------------------------------------- state: summary
state: dict[str, Any] = load("state")
s: str = state["summary"]
s = sub(s, "(proposed, see SCQ006)", "(the design's own reading, see SCQ006)")
s = sub(s, "and records who declared it and whether it was checked.",
        "and records who declared it and whether it was checked. The design also holds, for each product, its nutrition values and how each was arrived at, "
        "the certifications it holds and who granted them, where it comes from, the pictures that show it and the identifiers it is known by, "
        "and, for an ingredient, whether it was assessed for fraud and which ingredients may stand in for it.")
s = sub(s, "Whether a product is an ingredient is identified from the formulations it appears in.",
        "Whether a product is an ingredient is identified from the formulations it appears in and the suppliers authorised to supply it.")
s = sub(s, "which stays a judgement for the quality manager.", "which stays a judgement for the quality manager (assumption SCA027).")
s = sub(s, "(assumptions SCA012 and SCA014).",
        "(assumptions SCA012 and SCA014). It does not judge whether a claim meets its condition or misleads, which items a market requires on a pack, "
        "or whether a substance reaches the level that needs a statement (assumptions SCA017, SCA023, SCA024 and SCA026), and a product replaced by two products "
        "cannot be recorded with a single successor (assumption SCA021).")
s = sub(s, "belong to the proposed CPG Manufacturing and Supply Chain model.", "belong to the CPG Manufacturing and Supply Chain model.")
state["summary"] = s
save("state", state)

# ---------------------------------------------------------------- scope
scope: dict[str, Any] = load("scope")


def withdraw(list_name: str, ident: str, reason: str) -> None:
    lst: list[dict[str, Any]] = scope[list_name]
    hit = [x for x in lst if x["id"] == ident]
    assert len(hit) == 1, ident
    lst.remove(hit[0])
    hit[0].update({"scope_list": list_name, "status": "withdrawn", "withdrawn_reason": reason})
    scope["withdrawn_items"].append(hit[0])


withdraw("assumptions", "SCA004", "Not a fact about the design: who confirms a requirement is settled outside the document.")
withdraw("questions_unanswered", "SCQ002", "Not a question about the design: whether DDA records it is decided by DDA's own review.")

for a in scope["assumptions"]:
    if a["id"] == "SCA006":
        a["statement"] = ("The CPG Manufacturing and Supply Chain model is the companion of this one and owns the manufacturing detail this design leaves out. "
                          "The commercial and digital marketing models named in section 2.3 are the intended owners of the rest; whether they exist is not known (SCQ003).")
    if a["id"] == "SCA018":
        a["statement"] = sub(a["statement"], "found from the formulations it appears in, and is not recorded as a kind.",
                             "found from the formulations it appears in and the suppliers authorised to supply it, and is not recorded as a kind.")
scope["assumptions"] += [
    {"id": "SCA027", "statement": "The shelf life of a finished product is stated by the quality manager. The design holds the shelf life of each ingredient and does not work out the product's from them."},
    {"id": "SCA028", "statement": ("What depends on a market's rules hangs from the product's listing in that market: the items on the pack, the claims and the sales channels. "
                                   "Allergen and substance entries, and nutrition values, carry the market as a value of their own, because an ingredient, which is not itself listed in markets, has them too. "
                                   "The design does not check that a product has entries only for markets it is listed in.")},
]
for q in scope["questions_unanswered"]:
    if q["id"] == "SCQ006":
        q["note"] = ("Whether a recipe whose ingredients or quantities differ between two markets makes two products, each with its own identifier and formulation "
                     "(requirement REQ058 and assumption SCA025). It multiplies the products held for every market where the recipe differs. "
                     "If the answer is no, the recipe for each market would be held as a formulation version of one product, and the design would need the market each version applies to, which it does not hold.")
for o in scope["out_of_scope"]:
    if o["id"] == "SCO003":
        o["statement"] = sub(o["statement"], "yields and stoppages", "yields and stoppages. A batch number printed on a pack is in scope as a label item")
save("scope", scope)

# ---------------------------------------------------------------- requirements
reqs = load("requirements")
r = one(reqs, "REQ058")
r["statement"] = sub(r["statement"], "because the list of ingredients each pack declares then differs.", "because the ingredients each pack declares, or their order, then differ.")
r = one(reqs, "REQ032")
r["statement"] = sub(r["statement"], " The organisation also needs to learn of any change to the ingredient's declared contents, allergens, shelf life or nutrition, and of any loss of a site's certification. The loss of a site's certification is out of scope (SCO014).",
                     " The organisation also needs to learn of any change to the ingredient's declared contents, allergens, shelf life or nutrition.")
r = one(reqs, "REQ050")
r["statement"] = sub(r["statement"], "must be authorised by FDA.", "must be authorised by the United States Food and Drug Administration (FDA).")
save("requirements", reqs)

# ---------------------------------------------------------------- data requirements: each rule marked
drq = load("data-requirements")
BUILT, PEOPLE = "Built in: ", "Kept by people: "
marks: dict[str, list[str]] = {
    "DRQ001": [PEOPLE, BUILT], "DRQ004": [BUILT], "DRQ007": [BUILT], "DRQ008": [PEOPLE], "DRQ009": [BUILT], "DRQ010": [BUILT],
    "DRQ012": [BUILT], "DRQ014": [PEOPLE], "DRQ016": [PEOPLE], "DRQ019": [BUILT], "DRQ023": [PEOPLE, PEOPLE], "DRQ025": [BUILT],
    "DRQ026": [PEOPLE], "DRQ027": [PEOPLE], "DRQ029": [PEOPLE], "DRQ031": [BUILT], "DRQ034": [PEOPLE, BUILT],
}
for d in items(drq):
    if d.get("status") == "withdrawn":
        continue
    rules: list[str] = d["prevent_how"]
    if rules:
        assert d["id"] in marks and len(marks[d["id"]]) == len(rules), d["id"]
        d["prevent_how"] = [m + t for m, t in zip(marks[d["id"]], rules)]
    else:
        assert d["id"] not in marks, d["id"]
d16 = one(drq, "DRQ016")
d16["prevent_how"] = [sub(d16["prevent_how"][0], "so a lapsed certification is never shown as current.", "so a lapsed or revoked certification is never shown as current.")]
save("data-requirements", drq)

# ---------------------------------------------------------------- attributes
attrs = load("attributes")
alist = items(attrs)
assert not any(a["id"] == "ATR121" for a in alist)
for a in alist:
    if a["id"] == "ATR080":
        a["code"] = "ProductMarketsCountry"
    if a["id"] == "ATR108":
        a["definition"] = sub(a["definition"], "This fact is kept in this one place",
                              "It is stated in its own unit and not from the list of units of measure. This fact is kept in this one place")
rev = json.loads(json.dumps(next(a for a in alist if a["id"] == "ATR011")))
rev.update({"id": "ATR121", "code": "ProductCertificationsRevokedOn", "relationship_id": "REL006",
            "definition": "The date the certification was revoked, where it has been. This fact is kept in this one place for a certification.",
            "data_requirement_ids": ["DRQ016"], "evidence_source_ids": ["SRC001", "SRC015"]})
alist.append(rev)
save("attributes", attrs)

# ---------------------------------------------------------------- subjects, roles, verbs
subs_ = load("subjects")
b = one(subs_, "SBJ002")
b["definition"] = sub(b["definition"], "belong to which product and who issued each.", "belong to which product, and who issued each where the issuer is recorded.")
b = one(subs_, "SBJ020")
b["definition"] = sub(b["definition"], " It is not a named customer, and it is not a price.", "")
b = one(subs_, "SBJ021")
b["definition"] = sub(b["definition"], ", and it is not a document that gives evidence, which is a document.", ".")
save("subjects", subs_)

roles = load("roles")
b = one(roles, "ROL013")
b["definition"] = sub(b["definition"], " The pack names who is answerable for it.", "")
save("roles", roles)

verbs = load("verbs")
b = one(verbs, "REL007")
b["forward_verb"] = "names"
b = one(verbs, "REL006")
b["definition"] = sub(b["definition"], "and the number the body gave belong to the certification and are kept here.",
                      "and the number the body gave, and the date it was revoked where it has been, belong to the certification and are kept here.")
save("verbs", verbs)

# ---------------------------------------------------------------- sources
srcs = load("sources")
b = one(srcs, "SRC045")
b["why_included"] = "A news report on the Codex guidelines for stating an allergen as possibly present. It summarises the guidelines and is not the guidelines themselves."
b = one(srcs, "SRC019")
b["why_included"] = "A supplier's guide, used only to show that a supplier's statement about what it supplied is a document the organisation holds and can point to."
save("sources", srcs)

# ---------------------------------------------------------------- lookups
lks = load("lookups")
for l in items(lks):
    if l["id"] == "LKP001":
        l["definition"] = sub(l["definition"], "and the United Kingdom list fourteen allergens and eight substances.",
                              "and the United Kingdom list fourteen allergens and the same eight substances as the European Union's. The prefix GB means the United Kingdom, Northern Ireland included.")
    if l["definition"] and "which is identified from the formulations it appears in," in l["definition"]:
        l["definition"] = sub(l["definition"], "which is identified from the formulations it appears in,",
                              "which is identified from the formulations it appears in and the suppliers authorised to supply it,")
save("lookups", lks)
print("applied")
