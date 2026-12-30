# Minimal smoke test for the orchestrator skeleton

from sheetkeeper.core.orchestrator import SheetKeeper


def test_runs():
    sk = SheetKeeper("/tmp/dummy.zarr")
    result = sk.run((4201.0, 3186.0, 4602.0), out_dir="/tmp/sheetkeeper-test")
    assert "intervention_count" in result
    assert result["intervention_count"] >= 0
    print("Smoke test passed:", result["intervention_count"], "interventions")
