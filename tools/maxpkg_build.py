#!/usr/bin/env python3
"""Build a draft MAX .max package from an application directory.

The builder creates a ZIP container; it does not compile, sign, or execute apps.
"""
import argparse
import json
import os
import stat
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

MAX_MANIFEST_BYTES = 64 * 1024
REQUIRED = {"format", "format_version", "app_id", "name", "version", "entry", "abi", "permissions"}


def safe_archive_name(relative: Path) -> str:
    name = relative.as_posix()
    pure = PurePosixPath(name)
    if not name or pure.is_absolute() or ".." in pure.parts or "\\" in name:
        raise ValueError(f"unsafe package path: {name!r}")
    return name


def build(source: Path, output: Path) -> None:
    source = source.resolve(strict=True)
    if not source.is_dir():
        raise ValueError("source must be a directory")
    manifest_path = source / "manifest.json"
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise ValueError("source must contain a regular manifest.json")
    raw_manifest = manifest_path.read_bytes()
    if len(raw_manifest) > MAX_MANIFEST_BYTES:
        raise ValueError("manifest exceeds 64 KiB")
    manifest = json.loads(raw_manifest.decode("utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("manifest root must be a JSON object")
    missing = sorted(REQUIRED - manifest.keys())
    if missing:
        raise ValueError("manifest missing fields: " + ", ".join(missing))
    if manifest.get("format") != "max" or manifest.get("format_version") != "0.1":
        raise ValueError("unsupported MAX package format")
    if not isinstance(manifest.get("permissions"), list):
        raise ValueError("permissions must be an array")
    entry = manifest.get("entry")
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    entry_path = PurePosixPath(entry)
    if entry_path.is_absolute() or ".." in entry_path.parts or "\\" in entry:
        raise ValueError("unsafe entry path")
    entry_file = source.joinpath(*entry_path.parts)
    if not entry_file.is_file() or entry_file.is_symlink():
        raise ValueError("entry must point to a regular file in the source directory")

    output = output.resolve()
    files = []
    for current, dirs, names in os.walk(source, followlinks=False):
        current_path = Path(current)
        for directory in list(dirs):
            candidate = current_path / directory
            if candidate.is_symlink():
                raise ValueError(f"symlink not allowed: {candidate.relative_to(source)}")
        for filename in names:
            candidate = current_path / filename
            if candidate.is_symlink() or not stat.S_ISREG(candidate.lstat().st_mode):
                raise ValueError(f"only regular files are allowed: {candidate.relative_to(source)}")
            if candidate.resolve() == output:
                continue
            relative = candidate.relative_to(source)
            archive_name = safe_archive_name(relative)
            if archive_name == "manifest.json" and candidate != manifest_path:
                raise ValueError("duplicate manifest path")
            files.append((archive_name, candidate))
    names = [name for name, _ in files]
    if len(names) != len(set(names)):
        raise ValueError("duplicate package path")
    if "manifest.json" not in names:
        raise ValueError("manifest.json missing from package")
    if entry not in names:
        raise ValueError("entry file is not included in package")

    output.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=output.name + ".", suffix=".tmp", dir=output.parent)
    os.close(fd)
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for name, path in sorted(files):
                info = zipfile.ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                archive.writestr(info, path.read_bytes())
        os.replace(temporary, output)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    print(f"BUILT: {output}")
    print(f"Files: {len(files)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory containing manifest.json and app files")
    parser.add_argument("-o", "--output", required=True, type=Path, help="output .max file")
    args = parser.parse_args()
    try:
        build(args.source, args.output)
        return 0
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
