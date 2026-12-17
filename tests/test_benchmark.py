import runpy
from pathlib import Path

import pytest

from frozenlist import FrozenList, PyFrozenList


def test_benchmark_reports_available_implementations(
    capsys: pytest.CaptureFixture[str],
) -> None:
    script = Path(__file__).resolve().parents[1] / "benchmarks" / "benchmark.py"
    runpy.run_path(str(script), run_name="__main__")

    output = capsys.readouterr().out
    assert "python" in output.splitlines()
    assert ("extension" in output.splitlines()) == (FrozenList is not PyFrozenList)
    assert "construct and freeze" in output
    assert "hash" in output
