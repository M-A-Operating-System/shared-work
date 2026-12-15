"""Fourteenth reading (15 December 2026): factual findings. JSON first.

F06 REQ058 marked as the design's reading in its own row; F08 what is dated (SCA005).

Usage: python3 apply_reading14_fixes_1215.py <package-dir>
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


scope: dict[str, Any] = load("scope")
for a in scope["assumptions"]:
    if a["id"] == "SCA005":
        a["statement"] = sub(a["statement"], "markets, channels and pictures.", "markets, channels, origins and pictures. Fraud assessments and supplier documents carry the date they were made and not a period of validity.")
save("scope", scope)

reqs = load("requirements")
r = next(x for x in reqs if x["id"] == "REQ058") if isinstance(reqs, list) else next(x for x in next(v for v in reqs.values() if isinstance(v, list)) if x["id"] == "REQ058")
r["statement"] = "Design reading, open until SCQ006 is answered: " + r["statement"][0].lower() + r["statement"][1:]
r["statement"] = sub(r["statement"], "This is the design's own reading of the identity rules, open until the regulatory lead answers SCQ006.", "The sources give the identity rules and do not state this market rule.")
save("requirements", reqs)
print("applied")
