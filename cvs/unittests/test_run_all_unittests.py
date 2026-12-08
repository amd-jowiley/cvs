'''
Copyright 2025 Advanced Micro Devices, Inc.
All rights reserved.
'''

import os
import sys
import tempfile
import textwrap
import unittest

from run_all_unittests import undiscovered_test_files

PASSING_TEST = '''
import unittest


class T(unittest.TestCase):
    def test_ok(self):
        pass
'''


class TestUndiscoveredTestFiles(unittest.TestCase):
    """Discovery is run on a throwaway tree so the check is exercised against real loader output."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name
        self._modules_before = set(sys.modules)

    def tearDown(self):
        if self.root in sys.path:
            sys.path.remove(self.root)
        for name in set(sys.modules) - self._modules_before:
            del sys.modules[name]
        self._tmp.cleanup()

    def _write(self, rel_path, text):
        path = os.path.join(self.root, rel_path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fp:
            fp.write(textwrap.dedent(text))

    def _package(self, name, test_file, text):
        self._write(f"{name}/__init__.py", "")
        self._write(f"{name}/unittests/__init__.py", "")
        self._write(f"{name}/unittests/{test_file}", text)

    def _undiscovered(self):
        suite = unittest.TestLoader().discover(start_dir=self.root, pattern="test_*.py", top_level_dir=self.root)
        return undiscovered_test_files(suite, self.root)

    def test_a_test_file_in_a_package_is_discovered(self):
        self._package("okpkg", "test_ok.py", PASSING_TEST)
        self.assertEqual(self._undiscovered(), [])

    def test_a_directory_without_a_package_marker_is_reported(self):
        self._package("okpkg", "test_ok.py", PASSING_TEST)
        self._write("nopkg/unittests/test_skipped.py", PASSING_TEST)
        self.assertEqual(self._undiscovered(), [os.path.join("nopkg", "unittests", "test_skipped.py")])

    def test_a_test_file_that_fails_to_import_counts_as_discovered(self):
        self._package("brokenpkg", "test_broken.py", "import module_that_does_not_exist\n")
        self.assertEqual(self._undiscovered(), [])


if __name__ == "__main__":
    unittest.main()
