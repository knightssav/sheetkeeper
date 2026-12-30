"""Global topology prior.

Coarse radial / winding ordering that every local decision is scored against.
A path that is locally continuous but jumps more than one winding is rejected.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class SheetIndex:
    """Minimal sheet index: radial bins → expected winding number."""

    bins: list[float]
    expected_winding: list[int]

    def score(self, point: tuple[float, float, float], claimed_winding: int) -> float:
        """Score a claimed winding against this index.

        v0.1 stub: returns 1.0 unconditionally. The real implementation
        (spiral fit or seed-derived radii, bin lookup, 0.0 on a violation
        of more than one winding, fractional in between) is not in v0.1.
        """
        return 1.0

    def summary(self) -> dict:
        return {"n_bins": len(self.bins), "winding_range": (min(self.expected_winding), max(self.expected_winding))}


class TopologyPrior:
    def fit_or_load(self, volume_path: Path, seed: tuple[float, float, float]) -> SheetIndex | None:
        """Load an existing spiral fit if present, otherwise fit a coarse radial ordering from seeds."""
        # Placeholder — real version reads spiral-fitting output or builds from high-confidence seeds
        return SheetIndex(bins=[0.0, 100.0, 200.0], expected_winding=[0, 1, 2])
