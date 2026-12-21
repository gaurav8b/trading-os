"""Minimal append-only decision journal with JSONL persistence."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class JournalEntry:
    instrument: str
    thesis: str
    planned_risk: str
    invalidation: str
    outcome_notes: str = ""
    created_at: str = ""

    @classmethod
    def create(
        cls, *, instrument: str, thesis: str, planned_risk: str,
        invalidation: str, outcome_notes: str = ""
    ) -> "JournalEntry":
        required = (instrument.strip(), thesis.strip(), planned_risk.strip(), invalidation.strip())
        if not all(required):
            raise ValueError("instrument, thesis, planned_risk and invalidation are required")
        return cls(
            instrument=required[0], thesis=required[1], planned_risk=required[2],
            invalidation=required[3], outcome_notes=outcome_notes,
            created_at=datetime.now(timezone.utc).isoformat(),
        )


def append_entry(path: str | Path, entry: JournalEntry) -> None:
    """Append one JSON object per line; does not rewrite previous entries."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(asdict(entry), ensure_ascii=False) + "\n")
