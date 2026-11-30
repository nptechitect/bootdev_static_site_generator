# src/bdssc_testcase.py
import os
import tempfile
import unittest
from pathlib import Path
from bdssc_test_globals import *

def test_root() -> Path:
    path = os.environ.get("BDSSC_TEST_ROOT")
    if path is None:
        path = tempfile.mkdtemp(prefix=PREFIX)
        os.environ["BDSSC_TEST_ROOT"] = path
    return Path(path)

class TempDirTestCase(unittest.TestCase):
    class_dir: Path
    tmp: Path

    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.class_dir = test_root() / cls.__name__
        cls.class_dir.mkdir(parents=True, exist_ok=True)

    def setUp(self) -> None:
        super().setUp()
        self.tmp = self.class_dir / self._testMethodName
        self.tmp.mkdir(parents=True, exist_ok=True)
        