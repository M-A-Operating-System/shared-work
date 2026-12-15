"""Readiness fixes of 14 December 2026: two stale source notes and the retired editorial record.

Usage: python3 apply_readiness_fixes_1214.py <package-dir>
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


WHY: dict[str, str] = {
    "SRC021": "Quotes the supplier-notification clause of an audit standard in a practitioner forum. It is read beside the standard's own wording and adds how the clause is applied in practice.",
    "SRC024": "Industry guidance saying a shelf life belongs to ingredients and part-made goods, not only to what is sold. It is read beside the regulator's own guidance.",
}
sources: list[dict[str, Any]] = load("sources")
for s in sources:
    if s["id"] in WHY:
        s["why_included"] = WHY[s["id"]]
save("sources", sources)

state: dict[str, Any] = load("state")
state["editorial"] = {}
save("state", state)
print("updated", len(WHY), "source notes; editorial record cleared")
