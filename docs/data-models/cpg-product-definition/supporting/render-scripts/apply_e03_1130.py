"""E03: re-source REQ006, REQ025, REQ031, REQ032 from primary texts (30 November 2026).

Usage: python3 apply_e03_1130.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG = Path(sys.argv[1])
Row = dict[str, Any]
DATE = "2026-11-30"


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


sources: list[Row] = load("sources")
assert not any(s["id"] == "SRC061" for s in sources)
by_id = {s["id"]: s for s in sources}


def src(n: int, title: str, org: str, url: str, typ: str, applies: str, establishes: str, why: str, scopes: list[str]) -> Row:
    return {"id": f"SRC{n:03d}", "title": title, "organisation": org, "url": url, "retrieved": DATE, "scope_ids": scopes, "type": typ,
            "establishes": establishes, "why_included": why, "status": "active", "withdrawn_reason": None, "applies": applies}


sources += [
    src(61, "Shelf-life guidance for food businesses, version 1.2 (March 2025)", "Food Standards Scotland",
        "https://www.foodstandards.gov.scot/downloads/Shelf-life_guidance_2025.pdf", "regulatory", "United Kingdom",
        ("Shelf-life setting is part of a food business's hazard analysis procedures. The shelf life of a ready-to-eat food cannot exceed that of its shortest-lived ingredient "
         "unless further processing inhibits microorganisms, and an ingredient with a use-by date that is not further processed keeps that date."),
        "Why the shelf life of an ingredient has to be known: it limits the shelf life of what is made from it.", by_id["SRC024"]["scope_ids"]),
    src(62, "Regulation (EU) No 1169/2011, Article 8: responsibilities", "UK Government (legislation.gov.uk)",
        "https://www.legislation.gov.uk/eur/2011/1169/article/8/data.htm", "regulatory", "European Union and United Kingdom",
        ("The operator responsible for the food information ensures it is present and accurate, an operator may not supply food it knows or presumes is non-compliant, "
         "an operator is responsible for any change it makes to the information, and an operator that supplies another business must provide sufficient information "
         "for that business to meet its own obligation."),
        "That a change to an ingredient is the business's responsibility to carry to the label, and that a supplier must pass on what the buyer needs.",
        by_id["SRC020"]["scope_ids"]),
    src(63, "21 CFR 117.415: responsibilities of the receiving facility", "Legal Information Institute, Cornell Law School (text of the regulation)",
        "https://www.law.cornell.edu/cfr/text/21/117.415", "regulatory", "United States",
        ("The receiving facility approves its suppliers and determines and conducts appropriate verification activities. A supplier's own determination of verification "
         "activities or its own review of its records does not count as verification."),
        "That a buyer may rely on a supplier's statement only to the extent it has checked it, so the model records both.", by_id["SRC026"]["scope_ids"]),
    src(64, "SQF Food Safety Code: Food Manufacturing, Edition 10, requirement 2.3.2.4", "Safe Quality Food Institute",
        "https://www.sqfi.com/the-sqf-code/choose-your-code/library-of-codes/food-manufacturing", "standard", "Global SQF certification",
        ("Site management must require raw material suppliers to notify the site of changes in product composition where they could affect food sector packaging, "
         "design, processing or food safety."),
        "The certification scheme's own wording on what a supplier must tell the buyer.", by_id["SRC021"]["scope_ids"]),
]
save("sources", sources)

reqs: list[Row] = load("requirements")
for r in reqs:
    if r["id"] == "REQ006":
        r["source_ids"] = ["SRC062", "SRC020"]
    elif r["id"] == "REQ025":
        r["statement"] = ("A shelf life is held for ingredients and part-made goods as well as for finished products, because the shelf life of a finished product "
                          "cannot exceed that of its shortest-lived ingredient unless processing extends it.")
        r["source_ids"] = ["SRC061", "SRC024"]
    elif r["id"] == "REQ031":
        r["source_ids"] = ["SRC062", "SRC063", "SRC026", "SRC019"]
    elif r["id"] == "REQ032":
        r["statement"] = ("A supplier must tell the organisation of changes in an ingredient's composition that could affect its safety, packaging, design or processing. "
                          "The organisation also needs to learn of any change to the ingredient's declared contents, allergens, shelf life or nutrition, and of any loss "
                          "of a site's certification.")
        r["source_ids"] = ["SRC064", "SRC021", "SRC020"]
save("requirements", reqs)
print("E03 applied")
