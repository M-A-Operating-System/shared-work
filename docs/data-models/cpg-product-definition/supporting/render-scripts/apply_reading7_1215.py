"""Seventh reading, blocking finding only (15 December 2026): a shelf life need not carry a date mark.

Usage: python3 apply_reading7_1215.py <package-dir>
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


reqs: list[dict[str, Any]] = load("requirements")
for r in reqs:
    if r["id"] == "REQ026":
        assert r["statement"].startswith("A product carries a date mark")
        r["statement"] = ("Where a market requires a date mark, the product carries one: use-by where the food could soon become unsafe, best-before where it only loses quality, and the business labelling it decides which. "
                          "An ingredient, or a product sold where no date mark is required, may have a shelf life and carry none.")
save("requirements", reqs)
attrs: list[dict[str, Any]] = load("attributes")
for a in attrs:
    if a["id"] == "ATR055":
        a["mandatory"] = False
        a["definition"] = ("Which kind of date mark the product carries: use-by or best-before. It is left empty where the item carries no date mark, such as an ingredient or a product sold where none is required. "
                           "This fact is kept in this one place for a shelf life.")
save("attributes", attrs)
print("applied: reading 7 blocking fix")
