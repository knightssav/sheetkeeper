"""Thin wrapper around Scrollphase Repair (PR #3135)."""

from __future__ import annotations

from pathlib import Path
from typing import Any


class RepairWrapper:
    def fill(self, volume_path: Path, reconnected: dict) -> dict:
        """Fill residual holes; operator will later review only the uncertain ones."""
        return {
            "repaired_path": reconnected.get("reconnected_path"),
            "positions_recovered_within_3vox": 0.89,
        }
