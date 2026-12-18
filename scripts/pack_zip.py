"""Build a portable Step Code plugin ZIP with POSIX '/' entry names and CRC check."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "step.plugin.json"
SKILL = ROOT / "skills" / "opencua-windows" / "SKILL.md"


def main() -> None:
    meta = json.loads(MANIFEST.read_text(encoding="utf-8"))
    plugin_id = meta["id"]
    version = meta["version"]
    output = ROOT / f"{plugin_id}-{version}.zip"
    if output.exists():
        output.unlink()

    files = [MANIFEST, SKILL]
    entries = [(p, p.relative_to(ROOT).as_posix()) for p in files]
    for path, name in entries:
        if not path.is_file() or "\\" in name:
            raise ValueError(f"Invalid portable entry: {name}")

    with ZipFile(output, "x", compression=ZIP_DEFLATED, allowZip64=False) as archive:
        for path, name in entries:
            archive.write(path, arcname=name)

    with ZipFile(output) as archive:
        stored = [entry.orig_filename for entry in archive.infolist()]
        if stored != [name for _, name in entries] or archive.testzip() is not None:
            raise ValueError("Archive entries or CRC verification failed")

    print(f"Built portable plugin ZIP: {output} ({output.stat().st_size} bytes)")
    print("Entries:", stored)


if __name__ == "__main__":
    main()
