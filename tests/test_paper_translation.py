from __future__ import annotations

import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (
    ROOT / "profile/skills/personal-translate-paper-zh/scripts/validate_translation.py"
)
SPEC = importlib.util.spec_from_file_location("validate_paper_translation", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
validator = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = validator
SPEC.loader.exec_module(validator)

BODY = (
    "The main experiment compares a trained model with a fixed baseline using "
    "the same evaluation examples and reports the measured improvement [1]."
)
REFERENCE = (
    "An Author and Another Author. A long bibliography entry with publication "
    "details and many additional words that must not become source content."
)
APPENDIX = (
    "Additional implementation details include optimizer settings, learning "
    "rate schedules, independent random seeds, and data processing operations "
    "needed to reproduce our reported experiments [42]."
)


class PaperTranslationTest(unittest.TestCase):
    def test_bibliography_is_skipped_and_later_appendix_is_retained(self) -> None:
        for reference_heading, appendix_heading in (
            ("## References", "## Appendix A"),
            ("### **7. References** ###", "#### A. Implementation details"),
            ("Bibliography\n============", "Appendix A\n----------"),
            ("## Works Cited", "### Supplementary material"),
        ):
            with self.subTest(reference_heading=reference_heading):
                source = (
                    f"# Paper\n\n{BODY}\n\n{reference_heading}\n\n"
                    f"{REFERENCE}\n\n{appendix_heading}\n\n{APPENDIX}\n"
                )
                self.assertEqual(validator.source_blocks(source), [BODY, APPENDIX])

    def test_paper_without_appendix_or_bibliography_keeps_body(self) -> None:
        for ending in ("", f"\n\n## References\n\n{REFERENCE}\n"):
            with self.subTest(has_bibliography=bool(ending)):
                self.assertEqual(
                    validator.source_blocks(f"# Paper\n\n{BODY}{ending}"), [BODY]
                )

    def test_appendix_participates_in_fidelity_validation(self) -> None:
        scratch = ROOT / "tmp"
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="translation-validation-", dir=scratch) as work:
            source_path = Path(work) / "paper.extracted.md"
            final_path = Path(work) / "paper.zh.md"
            source_path.write_text(
                f"# Paper\n\n{BODY}\n\n## References\n\n{REFERENCE}\n\n"
                f"## Appendix A\n\n{APPENDIX}\n", encoding="utf-8"
            )
            final = (
                f"# 论文\n\n> {BODY}\n\n正文翻译。\n\n## 附录\n\n"
                f"> {APPENDIX}\n\n附录翻译。\n"
            )
            final_path.write_text(final, encoding="utf-8")
            command = [
                sys.executable, "-B", str(SCRIPT), str(source_path), str(final_path), "--strict"
            ]
            complete = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(complete.returncode, 0, complete.stdout + complete.stderr)
            final_path.write_text(final.replace(" [42]", ""), encoding="utf-8")
            incomplete = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(incomplete.returncode, 1, incomplete.stdout + incomplete.stderr)
            self.assertIn("遗漏原文引用", incomplete.stdout)


if __name__ == "__main__":
    unittest.main()
