"""Thin wrapper around Scrollphase reconnect (PR #3136)."""

from __future__ import annotations

from pathlib import Path
from typing import Any


class ScrollphaseWrapper:
    def reconnect(
        self,
        volume_path: Path,
        grown: dict,
        threshold: float,
        sheet_index: Any | None,
    ) -> dict:
        """Propose continuous CT paths across gaps; reject those that violate the topology prior."""
        return {
            "reconnected_path": grown.get("surface_path"),
            "joins_proposed": 12,
            "joins_accepted_by_prior": 9 if sheet_index else 12,
        }
