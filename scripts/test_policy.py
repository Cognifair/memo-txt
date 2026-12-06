"""Policy-driven TXT boundaries and standalone delivery; offline, temporary files only."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from card_limits import limits_for, utf16_length
from lint_txt import lint_text

ROOT = Path(__file__).resolve().parent.parent


def body_of_length(length):
    prefix = "Q\n---\n"
    remaining = length - utf16_length(prefix)
    return prefix + "😀" * (remaining // 2) + "中" * (remaining % 2)


def container(length):
    return "牌组名称：测试\n牌组简介：\n### 第一章\n" + body_of_length(length) + "\n===\n"


class PolicyTests(unittest.TestCase):
    def test_actual_linter_soft_and_hard_utf16_boundaries(self):
        for member in ("pro", "free"):
            limits = limits_for(member)
            for size, ok, warning in ((limits["soft"], True, False),
                                       (limits["soft"] + 1, True, True),
                                       (limits["hard"], True, True),
                                       (limits["hard"] + 1, False, False)):
                with self.subTest(member=member, size=size):
                    result = lint_text(container(size), char_limit=limits["hard"], warn_limit=limits["soft"])
                    self.assertEqual(result["ok"], ok)
                    self.assertEqual(result["max_card_length"], size)
                    self.assertEqual(any(x["code"] == "card_near_limit" for x in result["warnings"]), warning)

    def test_finalizer_defaults_free_and_explicit_pro(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            file = base / "cards.txt"
            file.write_text(container(limits_for("free")["hard"] + 1), encoding="utf-8")
            command = [sys.executable, "-B", str(ROOT / "scripts/finalize_txt.py"), str(file)]
            free = subprocess.run(command, cwd=base, capture_output=True, text=True, encoding="utf-8", timeout=10)
            pro = subprocess.run(command + ["--member", "pro"], cwd=base,
                                 capture_output=True, text=True, encoding="utf-8", timeout=10)
            self.assertEqual(free.returncode, 1, free.stdout + free.stderr)
            self.assertEqual(pro.returncode, 0, pro.stdout + pro.stderr)
            self.assertIn(str(limits_for("pro")["hard"]), pro.stdout)
            self.assertNotIn("交付自检：导入教程已附", free.stdout)

    def test_txt_works_without_cardest_or_other_skill_directories(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            standalone = base / "standalone"
            (standalone / "scripts").mkdir(parents=True)
            (standalone / "references/assets").mkdir(parents=True)
            for name in ("finalize_txt.py", "lint_txt.py", "card_limits.py", "import_guide.py"):
                shutil.copyfile(ROOT / "scripts" / name, standalone / "scripts" / name)
            shutil.copyfile(ROOT / "references/card-length-policy.json", standalone / "references/card-length-policy.json")
            shutil.copyfile(ROOT / "references/assets/import-flow-36b59d.gif",
                            standalone / "references/assets/import-flow-36b59d.gif")
            file = base / "cards.txt"
            file.write_text(container(50), encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(standalone / "scripts/finalize_txt.py"), str(file)],
                                    cwd=base, capture_output=True, text=True, encoding="utf-8", timeout=10)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
