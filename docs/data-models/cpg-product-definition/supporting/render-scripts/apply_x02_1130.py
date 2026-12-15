"""X02: state the point of contact between a batch and a formulation (30 November 2026).

Usage: python3 apply_x02_1130.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG = Path(sys.argv[1])


def load(name: str) -> Any:
    return json.loads((PKG / f"{name}.json").read_text())


def save(name: str, data: Any) -> None:
    (PKG / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


scope: dict[str, Any] = load("scope")
assert not any(a["id"] == "SCA022" for a in scope["assumptions"])
scope["assumptions"].append({"id": "SCA022", "statement": (
    "The quantities of what goes into a product are held here and only here. A batch made by the manufacturing model refers to a product, and the formulation it was made to "
    "is the version of that product's formulation in force on the date the batch was made. What a batch actually used is held by the manufacturing model, not here. "
    "Where a product's formulation differs by market, the batch does not say which market's version it was made to.")})
save("scope", scope)

state: dict[str, Any] = load("state")
hit = [t for t in state["scenarios"] if t["id"] == "SCN025"]
assert len(hit) == 1
hit[0]["reason"] = hit[0]["reason"].replace(
    "is a manufacturing question and out of scope.",
    "is a manufacturing question and out of scope. A batch reaches the formulation through its product and the date it was made (SCA022).")
assert "SCA022" in hit[0]["reason"]
save("state", state)
print("X02 applied")
