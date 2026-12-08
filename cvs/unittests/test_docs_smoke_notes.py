"""Docs carry the notes operators tripped over: Wan2.2 suite naming and smoke-run thresholds."""

import os
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")


def _read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as handle:
        return handle.read()


class TestDocsSmokeNotes(unittest.TestCase):
    def test_xdit_pages_explain_the_wan22_file_vs_suite_name(self):
        for page in (
            "docs/how-to/test-suites/inference/xdit.rst",
            "docs/reference/configuration-files/inference/xdit.rst",
        ):
            text = _read(page)
            self.assertIn("xdit_wan22_i2v_14b_diffusers_single", text, page)
            self.assertIn("``i2v`` appears only in the suite name", text, page)

    def test_vllm_and_atom_pages_warn_about_cut_down_smoke_runs(self):
        for page in (
            "docs/how-to/test-suites/inference/vllm.rst",
            "docs/how-to/test-suites/inference/atom.rst",
        ):
            self.assertIn("calibrated for the packaged prompt count", _read(page), page)


if __name__ == "__main__":
    unittest.main()
