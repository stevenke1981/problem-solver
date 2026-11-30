#!/usr/bin/env python3
"""Offline package and installer test suite for the problem-solver Agent Skill.

Uses isolated temporary directories only; never touches real user skill folders
or makes network calls.
"""

from __future__ import annotations

import os
import platform
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
INSTALL_PS1 = SCRIPTS_DIR / "install.ps1"
INSTALL_SH = SCRIPTS_DIR / "install.sh"


def run_proc(args: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    merged_env = os.environ.copy()
    merged_env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        args,
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=merged_env,
        timeout=60,
        check=False,
    )


class SkillSpecTests(unittest.TestCase):
    def test_skill_md_frontmatter_and_references(self) -> None:
        skill_md = REPO_ROOT / "SKILL.md"
        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertTrue(text.startswith("---\n"))
        self.assertLessEqual(len(lines), 500)

        end_idx = lines.index("---", 1)
        fm_text = "\n".join(lines[1:end_idx])
        self.assertIn("name: problem-solver", fm_text)
        self.assertIn("Do not", fm_text)

        for line in lines[1:end_idx]:
            if line.startswith("description:"):
                desc = line.split(":", 1)[1].strip()
                self.assertGreaterEqual(len(desc), 40)
                self.assertLessEqual(len(desc), 1024)

        # Verify every relative markdown link in SKILL.md resolves to an existing file
        for rel in re.findall(r"\((references/[A-Za-z0-9._/\-]+)\)", text):
            self.assertTrue((REPO_ROOT / rel).is_file(), f"Missing referenced file: {rel}")

        for expected in (
            "references/antigravity.md",
            "references/claude-code.md",
            "references/opencode.md",
            "references/acceptance-tests.md",
        ):
            self.assertIn(expected, text)
            self.assertTrue((REPO_ROOT / expected).is_file())

    def test_openai_yaml_exists(self) -> None:
        content = (REPO_ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("interface:", content)
        self.assertIn("display_name:", content)
        self.assertIn("short_description:", content)


class InstallerTests(unittest.TestCase):
    def test_install_ps1_flow(self) -> None:
        shell = shutil.which("pwsh") or shutil.which("powershell")
        if platform.system() != "Windows" or not shell:
            self.skipTest("PowerShell installer test runs on Windows with pwsh/powershell")

        with tempfile.TemporaryDirectory(prefix="psolver-home-") as tmp:
            fake_home = Path(tmp)
            dry = run_proc([shell, "-NoProfile", "-File", str(INSTALL_PS1), "-Agent", "all", "-HomePath", str(fake_home), "-DryRun"])
            self.assertEqual(dry.returncode, 0, dry.stdout + dry.stderr)
            self.assertIn("would create", dry.stdout)

            inst = run_proc([shell, "-NoProfile", "-File", str(INSTALL_PS1), "-Agent", "all", "-HomePath", str(fake_home)])
            self.assertEqual(inst.returncode, 0, inst.stdout + inst.stderr)
            for rel in (
                ".claude/skills/problem-solver",
                ".codex/skills/problem-solver",
                ".gemini/config/skills/problem-solver",
                ".agents/skills/problem-solver",
            ):
                dest = fake_home / rel
                self.assertTrue((dest / "SKILL.md").is_file(), f"Missing SKILL.md in {dest}")
                self.assertTrue((dest / "references" / "antigravity.md").is_file())

            # Optional opencode target works explicitly
            oc = run_proc([shell, "-NoProfile", "-File", str(INSTALL_PS1), "-Agent", "opencode", "-HomePath", str(fake_home)])
            self.assertEqual(oc.returncode, 0, oc.stdout + oc.stderr)
            self.assertTrue((fake_home / ".config" / "opencode" / "skills" / "problem-solver" / "SKILL.md").is_file())

            # Re-install backs up outside skills directories
            reinst = run_proc([shell, "-NoProfile", "-File", str(INSTALL_PS1), "-Agent", "agy", "-HomePath", str(fake_home)])
            self.assertEqual(reinst.returncode, 0, reinst.stdout + reinst.stderr)
            self.assertIn("backup:", reinst.stdout)

            # Refuses to overwrite a git clone
            codex_dest = fake_home / ".codex" / "skills" / "problem-solver"
            (codex_dest / ".git").mkdir()
            refused = run_proc([shell, "-NoProfile", "-File", str(INSTALL_PS1), "-Agent", "codex", "-HomePath", str(fake_home)])
            self.assertEqual(refused.returncode, 1)
            self.assertIn("git clone", refused.stdout)

            bad = run_proc([shell, "-NoProfile", "-File", str(INSTALL_PS1), "-Agent", "unknown", "-HomePath", str(fake_home)])
            self.assertEqual(bad.returncode, 2)

    def test_install_sh_flow(self) -> None:
        bash = None
        if platform.system() == "Windows":
            git_bash = Path(r"C:\Program Files\Git\bin\bash.exe")
            if git_bash.is_file():
                bash = str(git_bash)
        if not bash:
            found = shutil.which("bash")
            if found and not (platform.system() == "Windows" and "system32" in found.lower()):
                bash = found
        if not bash:
            self.skipTest("bash not installed")

        syntax = run_proc([bash, "-n", str(INSTALL_SH)])
        self.assertEqual(syntax.returncode, 0, syntax.stderr)

        with tempfile.TemporaryDirectory(prefix="psolver-sh-") as tmp:
            fake_home = Path(tmp).as_posix()
            script_posix = INSTALL_SH.as_posix()

            dry = run_proc([bash, script_posix, "--agent", "all", "--home", fake_home, "--dry-run"])
            self.assertEqual(dry.returncode, 0, dry.stdout + dry.stderr)
            self.assertIn("would create", dry.stdout)

            inst = run_proc([bash, script_posix, "--agent", "agy,opencode", "--home", fake_home])
            self.assertEqual(inst.returncode, 0, inst.stdout + inst.stderr)
            self.assertTrue((Path(tmp) / ".gemini" / "config" / "skills" / "problem-solver" / "SKILL.md").is_file())
            self.assertTrue((Path(tmp) / ".config" / "opencode" / "skills" / "problem-solver" / "SKILL.md").is_file())

            reinst = run_proc([bash, script_posix, "--agent", "agy", "--home", fake_home])
            self.assertEqual(reinst.returncode, 0, reinst.stdout + reinst.stderr)
            self.assertIn("backup:", reinst.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
