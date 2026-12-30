"""SheetKeeper Orchestrator — main entry point.

Coordinates the global topology prior, the three local primitives,
the decision-to-data loop, and the uncertainty-guided review.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .topology import TopologyPrior
from .uncertainty import UncertaintyReview
from ..wrappers.retrace import RetraceWrapper
from ..wrappers.scrollphase import ScrollphaseWrapper
from ..wrappers.repair import RepairWrapper


class SheetKeeper:
    def __init__(self, volume_path: str | Path, decisions_path: str | Path | None = None):
        self.volume_path = Path(volume_path)
        self.decisions_path = Path(decisions_path) if decisions_path else None
        self.topology = TopologyPrior()
        self.retrace = RetraceWrapper()
        self.scrollphase = ScrollphaseWrapper()
        self.repair = RepairWrapper()
        self.review = UncertaintyReview()

    def run(
        self,
        seed: tuple[float, float, float],
        reviewed_center: tuple[float, float, float] | None = None,
        out_dir: str | Path = "proposal",
    ) -> dict[str, Any]:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)

        # 1. Global topology prior
        sheet_index = self.topology.fit_or_load(self.volume_path, seed)

        # 2. Ensemble of local hypotheses
        hypotheses = []
        for use_prior in (True, False):
            for reconnect_thresh in (0.6, 0.75):
                h = self._run_hypothesis(
                    seed, reviewed_center, sheet_index, use_prior, reconnect_thresh
                )
                hypotheses.append(h)

        # 3. Uncertainty-guided review
        agreement, disagreements = self.review.partition(hypotheses)
        ranked = self.review.rank_by_unlocked_area(disagreements)

        # 4. Write proposal + audit
        proposal = {
            "seed": seed,
            "reviewed_center": reviewed_center,
            "pre_accepted_area_cm2": agreement.get("area_cm2", 0.0),
            "disagreements": ranked,
            "intervention_count": len(ranked),
            "sheet_index_summary": sheet_index.summary() if sheet_index else None,
            # v0.1 logs operator decisions but never applies a bias (v0.2).
            "bias_applied": False,
            "bias_version": None,
        }
        (out / "proposal.json").write_text(json.dumps(proposal, indent=2))
        (out / "audit.txt").write_text(self._format_audit(proposal))

        return proposal

    def _run_hypothesis(
        self,
        seed,
        reviewed_center,
        sheet_index,
        use_prior: bool,
        reconnect_thresh: float,
    ) -> dict:
        # Thin wrappers; real calls go to the existing tools
        grown = self.retrace.grow(
            self.volume_path, seed, reviewed_center, sheet_index if use_prior else None
        )
        reconnected = self.scrollphase.reconnect(
            self.volume_path, grown, reconnect_thresh, sheet_index if use_prior else None
        )
        repaired = self.repair.fill(self.volume_path, reconnected)
        return {"grown": grown, "reconnected": reconnected, "repaired": repaired, "use_prior": use_prior}

    def record_decision(self, site: dict, verdict: str) -> None:
        """Persist an operator accept/reject to the decision log.

        v0.1 logs decisions only. The bias that would consume this log is
        v0.2, so every record states bias_applied: false, bias_version: null.
        """
        if self.decisions_path is None:
            return
        record = {
            "site": site,
            "verdict": verdict,
            "bias_applied": False,
            "bias_version": None,
        }
        with self.decisions_path.open("a") as f:
            f.write(json.dumps(record) + "\n")

    def _format_audit(self, proposal: dict) -> str:
        lines = [
            "SheetKeeper audit",
            f"Pre-accepted area: {proposal['pre_accepted_area_cm2']:.2f} cm²",
            f"Disagreement sites requiring review: {proposal['intervention_count']}",
            "Bias applied: false (v0.1 logs operator decisions only; bias is v0.2)",
            "",
            "Ranked by area unlocked if resolved:",
        ]
        for i, d in enumerate(proposal["disagreements"][:20], 1):
            lines.append(f"  {i}. {d.get('area_cm2', 0):.2f} cm² — {d.get('reason', 'depth/sheet conflict')}")
        return "\n".join(lines)
