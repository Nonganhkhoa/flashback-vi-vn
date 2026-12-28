#!/usr/bin/env python3
"""Kiểm tra bản dịch tiếng Việt của Flashback so với bản gốc en_us.json.

In kết quả bằng tiếng Anh để chạy được trên console không hỗ trợ UTF-8.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFERENCE = ROOT / "reference" / "en_us.json"
VIETNAMESE = ROOT / "assets" / "flashback" / "lang" / "vi_vn.json"
PACK_META = ROOT / "pack.mcmeta"
PACK_ICON = ROOT / "pack.png"

PLACEHOLDER = re.compile(r"%(?:\d+\$)?[sdf%]|%\.\d+f")


def load(path: Path) -> dict:
    with path.open(encoding="utf-8-sig") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"{path} is not a JSON object")
    return data


def main() -> int:
    errors: list[str] = []

    en = load(REFERENCE)
    vi = load(VIETNAMESE)

    for key in en:
        if key not in vi:
            errors.append(f"Missing key: {key}")
    for key in vi:
        if key not in en:
            errors.append(f"Extra key: {key}")

    for key in en:
        if key not in vi:
            continue
        source, target = en[key], vi[key]
        if not isinstance(target, str) or not target.strip():
            errors.append(f"Empty or non-string value: {key}")
            continue
        if PLACEHOLDER.findall(source) != PLACEHOLDER.findall(target):
            errors.append(
                f"Placeholder mismatch at {key}: "
                f"{PLACEHOLDER.findall(source)} != {PLACEHOLDER.findall(target)}"
            )
        if source.count("\n") != target.count("\n"):
            errors.append(
                f"Newline count mismatch at {key}: "
                f"{source.count(chr(10))} != {target.count(chr(10))}"
            )

    try:
        meta = load(PACK_META)
        pack_format = meta["pack"]["pack_format"]
        if pack_format != 34:
            errors.append(f"pack_format should be 34 (Minecraft 1.21.1), got {pack_format}")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"Invalid pack.mcmeta: {exc}")

    if not PACK_ICON.is_file():
        errors.append("Missing pack.png")

    if errors:
        print(f"FAILED: {len(errors)} problem(s) found")
        for error in errors:
            print(" -", error)
        return 1

    print(f"OK: all {len(en)} keys match; placeholders and newlines are valid")
    print(f"OK: {VIETNAMESE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
