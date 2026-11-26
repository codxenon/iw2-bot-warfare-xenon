"""Build a CoD Xe-ready IW2 Bot Warfare release archive."""

from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile


ARCHIVE_PREFIX = "iw2bw"
SOURCE_DIRS = ("maps", "scriptdata", "scripts")
MOD_ROOT = Path("mods/mp_bots")
VERSION_PATTERN = re.compile(r'level\.bw_version\s*=\s*&?"([A-Za-z0-9][A-Za-z0-9._-]*)"')


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    version_file = repo_root / "maps/mp/bots/_bot.gsc"
    match = VERSION_PATTERN.search(version_file.read_text(encoding="utf-8"))
    if match is None:
        raise RuntimeError(f"Could not find level.bw_version in {version_file}")

    archive_path = repo_root / f"{ARCHIVE_PREFIX}-{match.group(1)}.zip"
    with TemporaryDirectory(dir=repo_root) as temporary_dir:
        temporary_archive = Path(temporary_dir) / archive_path.name
        with ZipFile(temporary_archive, "w", ZIP_DEFLATED) as archive:
            for source_name in SOURCE_DIRS:
                source_dir = repo_root / source_name
                if not source_dir.is_dir():
                    raise FileNotFoundError(f"Missing source directory: {source_dir}")

                for source_path in sorted(source_dir.rglob("*")):
                    if source_path.is_file() and source_path.name != ".gitkeep":
                        archive_name = MOD_ROOT / source_path.relative_to(repo_root)
                        archive.write(source_path, archive_name.as_posix())

        temporary_archive.replace(archive_path)

    print(f"Created {archive_path.name}")


if __name__ == "__main__":
    main()
