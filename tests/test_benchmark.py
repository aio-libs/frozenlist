import os
import subprocess
import sys
from pathlib import Path

import frozenlist
from frozenlist import FrozenList, PyFrozenList


def test_benchmark_reports_available_implementations() -> None:
    script = Path(__file__).resolve().parents[1] / "benchmarks" / "benchmark.py"
    package_root = Path(frozenlist.__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(script)],
        env={**os.environ, "PYTHONPATH": str(package_root)},
        capture_output=True,
        text=True,
        check=True,
    )
    output = result.stdout
    assert "python" in output.splitlines()
    assert ("extension" in output.splitlines()) == (FrozenList is not PyFrozenList)
    assert "construct and freeze" in output
    assert "hash" in output
