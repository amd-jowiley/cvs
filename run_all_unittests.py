# run_all_unittests.py
import glob
import os
import sys

import unittest

# unittest discovery skips a directory without __init__.py, silently; the self-check
# below turns that into a failure so a missing package marker cannot hide tests.
TEST_FILE_GLOB = "**/unittests/test_*.py"


def _loaded_test_files(suite, root):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from _loaded_test_files(test, root)
        elif isinstance(test, unittest.loader._FailedTest):
            # the method name is the dotted module name the loader could not import
            yield os.path.abspath(os.path.join(root, test._testMethodName.replace(".", os.sep) + ".py"))
        else:
            module = sys.modules.get(test.__class__.__module__)
            if module is not None and getattr(module, "__file__", None):
                yield os.path.abspath(module.__file__)


def undiscovered_test_files(suite, root="."):
    """Test files on disk under *root* that discovery did not load."""
    loaded = set(_loaded_test_files(suite, root))
    on_disk = {os.path.abspath(path) for path in glob.glob(os.path.join(root, TEST_FILE_GLOB), recursive=True)}
    return sorted(os.path.relpath(path, root) for path in on_disk - loaded)


def main():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all unit tests recursively from the cvs package
    suite.addTests(loader.discover(start_dir=".", pattern="test_*.py"))

    missing = undiscovered_test_files(suite)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    for path in missing:
        print(f"NOT DISCOVERED: {path} (is every parent directory a package?)", file=sys.stderr)

    # Return 0 if successful, 1 if failed
    return 0 if result.wasSuccessful() and not missing else 1


if __name__ == "__main__":
    sys.exit(main())
