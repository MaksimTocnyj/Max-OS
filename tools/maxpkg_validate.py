#!/usr/bin/env python3
"""Validate the structure of a draft .max ZIP package without executing it."""

import json
import sys
import zipfile
from pathlib import PurePosixPath

MAX_MANIFEST_BYTES = 64 * 1024
MAX_ARCHIVE_BYTES = 64 * 1024 * 1024
MAX_EXPANDED_BYTES = 128 * 1024 * 1024
MAX_FILES = 1024


def fail(message: str) -> int:
    print(f"INVALID: {message}", file=sys.stderr)
    return 1


def validate(path: str) -> int:
    try:
        with zipfile.ZipFile(path, "r") as archive:
            entries = archive.infolist()
            if len(entries) > MAX_FILES:
                return fail("too many archive entries")

            total_expanded = 0
            seen = set()
            for item in entries:
                name = item.filename
                if name in seen:
                    return fail(f"duplicate entry: {name}")
                seen.add(name)

                pure = PurePosixPath(name)
                if pure.is_absolute() or ".." in pure.parts or "\\" in name:
                    return fail(f"unsafe path: {name}")
                if item.flag_bits & 0x1:
                    return fail(f"encrypted entry not supported: {name}")
                # Reject Unix symlinks.
                mode = (item.external_attr >> 16) & 0o170000
                if mode == 0o120000:
                    return fail(f"symlink not allowed: {name}")

                total_expanded += item.file_size
                if total_expanded > MAX_EXPANDED_BYTES:
                    return fail("expanded content exceeds size limit")

            manifest_info = next(
                (entry for entry in entries if entry.filename == "manifest.json"),
                None,
            )
            if manifest_info is None:
                return fail("manifest.json is missing")
            if manifest_info.file_size > MAX_MANIFEST_BYTES:
                return fail("manifest exceeds size limit")
            if sum(item.compress_size for item in entries) > MAX_ARCHIVE_BYTES:
                return fail("compressed archive exceeds size limit")

            manifest = json.loads(archive.read(manifest_info).decode("utf-8"))
            required = {
                "format", "format_version", "app_id", "name",
                "version", "entry", "abi", "permissions",
            }
            missing = sorted(required - manifest.keys())
            if missing:
                return fail("manifest missing fields: " + ", ".join(missing))
            if manifest["format"] != "max":
                return fail("format must be 'max'")
            if manifest["format_version"] != "0.1":
                return fail("unsupported format_version")
            if not isinstance(manifest["permissions"], list):
                return fail("permissions must be an array")

            entry = manifest["entry"]
            if not isinstance(entry, str):
                return fail("entry must be a string")
            entry_path = PurePosixPath(entry)
            if entry_path.is_absolute() or ".." in entry_path.parts or "\\" in entry:
                return fail("unsafe entry path")
            if entry not in seen:
                return fail("entry payload does not exist in archive")

            print(f"VALID STRUCTURE: {path}")
            print(f"App: {manifest['name']} ({manifest['app_id']})")
            print("Note: validation does not authenticate or execute the payload.")
            return 0
    except (OSError, zipfile.BadZipFile, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return fail(str(exc))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: maxpkg_validate.py APP.max", file=sys.stderr)
        raise SystemExit(2)
    raise SystemExit(validate(sys.argv[1]))
