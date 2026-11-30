# run_tests.py
import os
import shutil
import sys
import tempfile
import unittest
from bdssc_test_globals import *
from pathlib import Path

def clear_old_runs() -> None:
    for old in Path(tempfile.gettempdir()).glob(f"{PREFIX}*"):
        if old.is_dir() and not old.is_symlink():
            shutil.rmtree(old, ignore_errors=True)

def main() -> int:
    clear_old_runs()
    root = Path(tempfile.mkdtemp(prefix=PREFIX))
    os.environ["BDSSC_TEST_ROOT"] = str(root)
    print(f"Test artifacts: {root}")

    prog = unittest.main(
        module=None,
        argv=["unittest", "discover", "-s", "src", *sys.argv[1:]],
        exit=False,
    )
    return 0 if prog.result.wasSuccessful() else 1

if __name__ == "__main__":
    sys.exit(main())