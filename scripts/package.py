"""Build the release files from a clean checkout using only the standard library."""
import hashlib
from pathlib import Path
from shutil import copyfile
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "five-hour-ping"
FILES = ("SKILL.md", "agents/openai.yaml", "scripts/preview.py")


def build(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"{NAME}.zip"
    preview = output / "preview.html"
    sources = {name: ROOT / "skills" / NAME / name for name in FILES}
    sources["LICENSE"] = ROOT / "LICENSE"
    # Fixed metadata and uncompressed entries make the small ZIP reproducible.
    with ZipFile(archive, "w", compression=ZIP_STORED) as bundle:
        for name, path in sources.items():
            entry = ZipInfo(f"{NAME}/{name}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, path.read_bytes())
    copyfile(ROOT / "docs" / "preview.html", preview)
    sums = "".join(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n"
        for path in (archive, preview)
    )
    (output / "SHA256SUMS").write_bytes(sums.encode("ascii"))


if __name__ == "__main__":
    output = ROOT / "dist"
    build(output)
    print(f"Release files written to {output}")
