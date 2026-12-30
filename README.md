# SheetKeeper Orchestrator

A single CPU pipeline that turns GrowPatch Retrace + Witness, Scrollphase reconnect, and Scrollphase Repair into one operator pass that produces more verified-correct surface with fewer human steps.

## What it does

Input: a trusted seed or reviewed patch + the local CT volume (and optional existing spiral fit).

1. **Global topology prior** — fit or load a coarse radial/winding ordering from the high-confidence seeds. Every subsequent local decision is scored against this sheet index. A locally continuous path that violates the global ordering by more than one winding is rejected or heavily down-ranked before the operator sees it.

2. **Local primitives** (called as thin wrappers around the tools already submitted):
   - GrowPatch Retrace locks the reviewed center and chooses one depth per ray.
   - Scrollphase proposes continuous CT paths to reconnect across gaps.
   - Scrollphase Repair fills residual holes using depth-profile matching.

3. **Decision-to-data loop (logging only in v0.1)** — every operator accept/reject is written as a labeled record (site, human verdict) to a JSONL decisions file. Each record carries `bias_applied: false` and `bias_version: null`. In v0.1 these records are **logged, never applied**: no run reads them back and no bias is applied to any depth choice. Loading the logged examples and applying a lightweight local bias to the depth choice is **v0.2** work, and no v0.1 text or output claims otherwise.

4. **Uncertainty-guided active review** — run a small ensemble of hypotheses (with/without spiral prior, different reconnection thresholds). Pre-accept every region where the hypotheses agree within 1 voxel. Present the operator only the disagreement map, ranked by area that would be unlocked if resolved.

Output: a single proposal surface plus an audit of what was frozen, what was reconnected, what still needs a human look, and the exact intervention count.

## Measured quantity

On the same public Paris 4 cubes already used in the three source PRs:

**human interventions per cm² of verified-correct surface**

Side-by-side against the current manual workflow and against the three tools used separately.

## Status

v0.1 skeleton. CPU only. No new learned weights required for the first version. MIT licensed. Designed to live under `scripts/sheetkeeper/` next to the existing three tools.

**v0.1 scope, stated plainly:** the global topology prior, the uncertainty partition, and the three wrappers are deterministic placeholder stubs in v0.1 (each module says so in its own docstrings). The orchestrator wires them end to end — prior, ensemble, partition, ranked review, proposal + audit — and the decision log is real, but the stub components return fixed fixture values. A demo CLI run therefore prints fixture numbers (pre-accepted area 4.2 cm², 2 disagreement sites); those numbers are **not measurements**. The Paris 4 measurement in `docs/MEASUREMENT.md` has not been run yet; it is run only when the stubs are replaced by the real tools. The decision-to-data bias is likewise **not** applied in v0.1 — see step 3 above.

## Reproduce

The package must sit in a folder named `sheetkeeper` with its parent directory on `PYTHONPATH` (cloning this repo as `sheetkeeper` and running from the parent directory does that). Then:

```bash
python -m sheetkeeper.cli --seed 4201 3186 4602 --volume path/to/cube.zarr --out proposal/
```

This runs the full v0.1 pass and writes `proposal/proposal.json` and `proposal/audit.txt`. In v0.1 the volume path is accepted but not read by the stub components, and the outputs carry the fixture values described under Status.

See `docs/MEASUREMENT.md` for the exact protocol on the Paris 4 cubes.
