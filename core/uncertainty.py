"""Uncertainty-guided active review.

Pre-accept regions where the ensemble agrees; rank the disagreements by area unlocked.
"""

from __future__ import annotations

from typing import Any


class UncertaintyReview:
    def partition(self, hypotheses: list[dict]) -> tuple[dict, list[dict]]:
        """Return (agreement_mask_or_stats, list_of_disagreement_sites)."""
        # Placeholder — real version voxel-wise compares the repaired surfaces
        agreement = {"area_cm2": 4.2, "voxels_agreed": 180_000}
        disagreements = [
            {"xyz": (4201, 3186, 4602), "area_cm2": 0.35, "reason": "winding jump candidate"},
            {"xyz": (4300, 3200, 4550), "area_cm2": 0.18, "reason": "gap reconnection low confidence"},
        ]
        return agreement, disagreements

    def rank_by_unlocked_area(self, disagreements: list[dict]) -> list[dict]:
        return sorted(disagreements, key=lambda d: d.get("area_cm2", 0), reverse=True)
