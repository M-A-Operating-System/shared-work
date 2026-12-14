"""Reword five attribute definitions so the new Attributes section carries no change vocabulary (14 December 2026).

Usage: python3 apply_attr_wording_1214.py <package-dir>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PKG: Path = Path(sys.argv[1])
EDITS: dict[str, tuple[str, str]] = {
    "ATR007": ("such as an allergen added or the order of ingredients altered", "such as an extra allergen or a different order of ingredients"),
    "ATR024": ("The date after which the identifier no longer identifies the product;", "The last date on which the identifier identifies the product;"),
    "ATR035": ("rather than being added directly,", "rather than being put in directly,"),
    "ATR064": ("What was changed and which rule decided", "What the change was and which rule decided"),
    "ATR085": ("after which buyers can no longer use it.", "after which buyers cannot use it."),
}

path: Path = PKG / "attributes.json"
attrs: list[dict[str, Any]] = json.loads(path.read_text())
by_id: dict[str, dict[str, Any]] = {a["id"]: a for a in attrs}
for aid, (old, new) in EDITS.items():
    d: str = by_id[aid]["definition"]
    assert d.count(old) == 1, (aid, old)
    by_id[aid]["definition"] = d.replace(old, new)
path.write_text(json.dumps(attrs, indent=2, ensure_ascii=False) + "\n")
print("reworded", len(EDITS), "definitions")
