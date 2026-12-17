"""Run test_regressions_2019.py against the 2019 code; every test must fail.

Usage, from python/:  uv run python tests/run_against_2019.py [git-ref]

It exports python/ at ``git-ref`` (by default the last commit with the
2019 code), copies every non-test ``.py`` file into one flat directory, the
way the 2019 imports expect, and runs the regression tests with
``DSA_2019_DIR`` pointing there. It exits non-zero if any test passes,
because then that test does not prove its bug. Needs the git history.
"""

from __future__ import annotations

import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

REF_2019 = "967eaa61d8e80355e1bde653c349e64ec849d794"
HERE = Path(__file__).resolve().parent


def export_2019(ref: str, dest: Path) -> None:
    archive = subprocess.run(
        ["git", "archive", "--format=tar", ref, "--", "."],
        cwd=HERE.parent,
        check=True,
        capture_output=True,
    ).stdout
    unpacked = dest / "tree"
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(unpacked, filter="data")
    flat = dest / "flat"
    flat.mkdir()
    for path in unpacked.rglob("*.py"):
        if not path.name.startswith("test_"):
            shutil.copy(path, flat / path.name)


def main() -> int:
    ref = sys.argv[1] if len(sys.argv) > 1 else REF_2019
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        export_2019(ref, work)
        report = work / "report.xml"
        env = {**os.environ, "DSA_2019_DIR": str(work / "flat")}
        subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                "-p",
                "no:cacheprovider",
                f"--junitxml={report}",
                str(HERE / "test_regressions_2019.py"),
            ],
            cwd=HERE.parent,
            env=env,
            check=False,
        )
        cases = list(ET.parse(report).getroot().iter("testcase"))
        # A passing test case has no <failure>, <error> or <skipped> child.
        passed = [c.get("name", "?") for c in cases if len(c) == 0]
        total = len(cases)
    if total == 0 or passed:
        print(f"{len(passed)} of {total} regression tests PASSED on {ref[:7]}: {passed}")
        return 1
    print(f"OK: all {total} regression tests fail on the 2019 code ({ref[:7]}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
