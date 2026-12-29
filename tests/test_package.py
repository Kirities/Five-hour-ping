import hashlib
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import parse_qs, urlparse
from zipfile import ZipFile

from scripts.package import build

ROOT = Path(__file__).resolve().parents[1]


class ReleaseTests(unittest.TestCase):
    def test_only_expected_files_and_license(self):
        with TemporaryDirectory() as directory:
            build(Path(directory))
            with ZipFile(Path(directory) / "five-hour-ping.zip") as archive:
                self.assertIsNone(archive.testzip())
                self.assertCountEqual(archive.namelist(), [
                    "five-hour-ping/SKILL.md",
                    "five-hour-ping/agents/openai.yaml",
                    "five-hour-ping/scripts/preview.py",
                    "five-hour-ping/LICENSE",
                ])
                for name in archive.namelist():
                    src = ROOT / "LICENSE" if name.endswith("/LICENSE") else ROOT / "skills" / name
                    self.assertEqual(archive.read(name), src.read_bytes())

    def test_reproducible_and_verified(self):
        with TemporaryDirectory() as directory:
            first, second = Path(directory) / "a", Path(directory) / "b"
            build(first)
            build(second)
            sums = (first / "SHA256SUMS").read_bytes()
            self.assertEqual(sums, (second / "SHA256SUMS").read_bytes())
            names = []
            for line in sums.decode("ascii").splitlines():
                digest, name = line.split("  ")
                names.append(name)
                self.assertEqual(digest, hashlib.sha256((first / name).read_bytes()).hexdigest())
            self.assertCountEqual(names, ["five-hour-ping.zip", "preview.html"])
            self.assertEqual((first / "preview.html").read_bytes(), (ROOT / "docs/preview.html").read_bytes())

    def test_start_links_match_the_request(self):
        guides = [(ROOT / path).read_text(encoding="utf-8") for path in ("README.md", "README.zh-CN.md")]
        for guide in guides:
            links = re.findall(r"https://chatgpt\.com/\?q=[^)]+", guide)
            self.assertEqual(len(links), 1)
            prompt = parse_qs(urlparse(links[0]).query)["q"][0]
            self.assertIn(prompt, guides[0])
            self.assertIn("every five hours", prompt)
            self.assertIn("Do not create duplicates", prompt)

    def test_local_documentation_links(self):
        for path in ROOT.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            for href in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', text):
                target = (href[0] or href[1]).split("#")[0]
                if target and not urlparse(target).scheme:
                    self.assertTrue((path.parent / target).exists(), f"{path.name} -> {target}")
