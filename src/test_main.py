import tempfile
import unittest
import shutil
from bdssc_testcase import TempDirTestCase
from consolecolors import *
from main import *

class TestMain(TempDirTestCase):

    def setUp(self) -> None:
        super().setUp()
        self.__create_samples()

    def __create_samples(self) -> None:
        # Create Directories
        public = Path(f"{self.tmp}/public").expanduser().resolve()
        static = Path(f"{self.tmp}/static").expanduser().resolve()
        os.mkdir(str(public))
        os.mkdir(str(static))

        # Copy files
        source = Path(f"~/Projects/bootdev_static_site_generator/static/").expanduser().resolve()
        shutil.copytree(str(source), str(static), dirs_exist_ok=True)


    def test_is_empty_dir(self):
        cases = [
            (f"{self.tmp}/public", True)
        ]

        print(f"\n{MAGENTA}=====Test is_empty_dir====={RESET}")
        for case in cases:
            print(f"{CYAN}__Case__{RESET}")
            print(f"  {GREEN}Target:{RESET} {case[0]}")
            print(f"  {GREEN}Expected:{RESET} {case[1]}")
            result = is_empty_dir(case[0])
            print(f"  {GREEN}Actual:{RESET} {result}")
            self.assertEqual(result, case[1])
            print()

    def test_empty_dir(self):
        cases = [
            (f"{self.tmp}/public", None, True, True),
            (f"{self.tmp}/public", [f"{self.tmp}/public/images/test.png"], True, True)
        ]

        print(f"\n{MAGENTA}=====Test empty_dir====={RESET}")
        for case in cases:
            print(f"{CYAN}__Case__{RESET}")
            print(f"  {GREEN}Target:{RESET} {case[0]}")
            print(f"  {GREEN}Files To create:{RESET} {case[1]}")
            print(f"  {GREEN}Recurse:{RESET} {case[2]}")
            print(f"  {GREEN}Expected:{RESET} {case[3]}")

            # Create files is supplied
            if case[1] is not None and len(case[1]) > 0:
                for file in case[1]:
                    file_path = Path(file).expanduser().resolve()
                    parent = file_path.parent
                    if not parent.exists():
                        parent.mkdir(parents=True, exist_ok=True)
                    if not file_path.exists():
                        file_path.touch(exist_ok=True)

            result = empty_dir(case[0])
            print(f"  {GREEN}Actual:{RESET} {result}")
            self.assertEqual(result, case[2])
            print()

            # Cleanup
            if case[1] is not None and len(case[1]) > 0:
                for file in case[1]:
                    file_path = Path(file).expanduser().resolve()
                    parent = file_path.parent
                    if file_path.exists():
                        file_path.unlink()
                    if parent.exists():
                        parent.rmdir()

    def test_copy_dir(self):
        cases = [
            (f"{self.tmp}/static", f"{self.tmp}/public", True)
        ]

        print(f"\n{MAGENTA}=====Test copy_dir=====")
        for case in cases:
            print(f"{CYAN}__Case__{RESET}")
            print(f"  {GREEN}Source:{RESET} {case[0]}")
            print(f"  {GREEN}Destination:{RESET} {case[1]}")

            result = copy_dir(case[0], case[1])

            self.assertEqual(result, case[2])

    def test_extract_title(self):
        cases = [
            (f"# This is the title", "This is the title"),
            (f"# This is the title\n\n## This one is not", "This is the title")
        ]

        print(f"\n=====Test extract_title====={RESET}")
        for case in cases:
            print(f"{CYAN}__Case__{RESET}")
            print(f"  {GREEN}Markdown:{RESET} {case[0]}")
            print(f"  {GREEN}Expected:{RESET} {case[1]}")
            result = extract_title(case[0])
            print(f"  {GREEN}Actual:{RESET} {result}")
            self.assertEqual(result, case[1])

if __name__ == "__main__":
    unittest.main()