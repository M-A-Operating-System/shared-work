"""Tenth reading (15 December 2026): the factual and clarity should-fix findings that need no structural decision. JSON first.

F3 plainer products paragraph; F6 one phrase for the companion manufacturing model; F8 REQ058 open until SCQ006; F10 shelf life figure;
F12 presence rule and what people must do; F21 wording; F23 market name form; F24 picture and trade item number.

Usage: python3 apply_reading10_fixes_1215.py <package-dir>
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
i = [k for k, p in enumerate(paras) if p.startswith("Products are held in two layers.")]
assert len(i) == 1
paras[i[0]] = ("Each size, format and pack count is a product in its own right, with its own identifiers, formulation, allergens and label. "
               "A logical product groups the variants that belong together and is never made, bought or sold itself. It exists only where there are variants to group, and a product with no variants is simply a product. "
               "Product is used by every industry, so the facts only a consumer goods product has sit in its consumer goods definition, which says whether a product is the grouping (Logical) or a variant that can be sold (Local). "
               "Whether a product is an ingredient is identified from the formulations it appears in and the suppliers authorised to supply it.")
state["summary"] = "\n\n".join(paras)
save("state", state)

scope: dict[str, Any] = load("scope")
scope["business"] = sub(scope["business"], "belong to the proposed CPG Manufacturing and Supply Chain model.", "belong to the companion CPG Manufacturing and Supply Chain model.")
scope["model"]["description"] = sub(scope["model"]["description"], "belong to a separate, proposed CPG Manufacturing and Supply Chain model.", "belong to the separate companion CPG Manufacturing and Supply Chain model.")
save("scope", scope)

reqs = load("requirements")
r = one(reqs, "REQ058")
r["statement"] = sub(r["statement"], "This is the design's own reading of the identity rules.", "This is the design's own reading of the identity rules, open until the regulatory lead answers SCQ006.")
save("requirements", reqs)

attrs = load("attributes")
a = one(attrs, "ATR053")
a["definition"] = sub(a["definition"], "This fact is kept in this one place", "The figure held is the shorter of the safe life and the quality life, which are not held separately. This fact is kept in this one place")
a = one(attrs, "ATR117")
a["definition"] = sub(a["definition"], "It is typed as the market is named in the lists, such as United States, and is not checked against the product's markets.",
                      "It is typed as the market's full name, such as United States, United Kingdom or European Union, and is not checked against the product's markets.")
save("attributes", attrs)

subs_ = load("subjects")
b = one(subs_, "SBJ021")
b["definition"] = sub(b["definition"], "You can rely on it for which side it shows and where the file is held.", "A picture is tied to a product, and so to its trade item number. You can rely on it for which side it shows and where the file is held.")
save("subjects", subs_)

drq = load("data-requirements")
d = one(drq, "DRQ014")
d["prevent_how"] = [sub(d["prevent_how"][0], "Kept by people: Every supplier authorisation has a start and an end date, so a lapsed authorisation is never treated as current.",
                        "Kept by people: the end date of a supplier authorisation is entered when it lapses, so a lapsed authorisation is never treated as current.")]
d = one(drq, "DRQ016")
d["prevent_how"] = [sub(d["prevent_how"][0], "Kept by people: Every certification has a start and an end date, so a lapsed or revoked certification is never shown as current.",
                        "Kept by people: the end date of a certification, or the date it was revoked, is entered when it happens, so a lapsed or revoked certification is never shown as current.")]
d = one(drq, "DRQ034")
d["prevent_how"].append("Kept by people: Only an allergen is recorded as possibly present; any other substance is recorded as contained.")
save("data-requirements", drq)
print("applied")
