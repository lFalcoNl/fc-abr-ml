"""R17 kit guard: the stage-look data and results of R15/R16 (realdash14/stagedata, realdash14/results/stage, realdash14/runs/stage) and the sealed test windows (datasets/puffer/windows4_test.*) must be ABSENT from a worker tree (R17 pre-registration:
nothing sealed is carried into the new run). Imported by play14 and decider14 at start-up and by screen_run.sh; refuses to start when any of the paths exists."""
from pathlib import Path

SEALED = ("realdash14/stagedata", "realdash14/results/stage", "realdash14/runs/stage", "datasets/puffer/windows4_test.npz", "datasets/puffer/windows4_test.json")   # + the PREREG4 sealed test windows (traces)


def assert_absent(root: Path | None = None) -> None:
    root = root or Path(__file__).resolve().parent.parent
    found = [p for p in SEALED if (root / p).exists()]
    if found:
        raise SystemExit(f"R17 kit refuses to start: sealed stage paths present in this tree: {found} (remove them; they are not part of the R17 tree)")


if __name__ == "__main__":
    assert_absent(); print("sealed_guard: stage paths absent")
