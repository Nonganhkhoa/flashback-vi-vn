#!/usr/bin/env python3
"""Đóng gói resource pack tiếng Việt của Flashback thành tệp ZIP phát hành."""

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    output_dir = ROOT / "dist"
    output_dir.mkdir(exist_ok=True)
    output = output_dir / f"Flashback-Vi-VN-{version}.zip"

    files = [
        "pack.mcmeta",
        "pack.png",
        "assets/flashback/lang/vi_vn.json",
        "LICENSE",
        "ATTRIBUTION.md",
    ]

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative in files:
            path = ROOT / relative
            if not path.is_file():
                raise SystemExit(f"Missing file to package: {relative}")
            archive.write(path, arcname=relative)

    print(f"Created: {output} ({output.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
