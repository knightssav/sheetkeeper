"""Thin wrapper around GrowPatch Retrace + Witness.

Real implementation shells out to or imports the tool from PR #3137.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


class RetraceWrapper:
    def grow(
        self,
        volume_path: Path,
        seed: tuple[float, float, float],
        reviewed_center: tuple[float, float, float] | None,
        sheet_index: Any | None,
    ) -> dict:
        """Lock reviewed center, choose one depth per ray, score against sheet_index if present."""
        # Placeholder return; replace with actual call
        return {
            "surface_path": str(volume_path.parent / "grown.tifxyz"),
            "locked_center": reviewed_center or seed,
            "wrong_sheet_hits_reduced": True,
        }
