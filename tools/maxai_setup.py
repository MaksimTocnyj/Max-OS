#!/usr/bin/env python3
"""Configure a MAX OS AI provider on the development machine.

The API key is entered interactively (not echoed) and stored outside the
repository with owner-only permissions. This is a developer-side bootstrap
utility, not yet the MAX OS graphical Settings app.
"""
from __future__ import annotations

import getpass
import json
import os
from pathlib import Path

PROVIDERS = {
    "1": ("openai", "https://api.openai.com/v1", "gpt-4.1-mini"),
    "2": ("gemini", "https://generativelanguage.googleapis.com/v1beta/openai", "gemini-2.5-flash"),
    "3": ("anthropic", "https://api.anthropic.com/v1", "claude-sonnet-4-20250514"),
    "4": ("custom", "", ""),
}


def main() -> int:
    print("MAX AI setup (developer preview)")
    print("1) OpenAI\n2) Gemini (OpenAI-compatible endpoint)\n3) Anthropic\n4) Custom provider")
    choice = input("Provider [1-4]: ").strip()
    if choice not in PROVIDERS:
        print("Unknown provider.")
        return 2

    provider, default_url, default_model = PROVIDERS[choice]
    base_url = input(f"API base URL [{default_url}]: ").strip() or default_url
    model = input(f"Model [{default_model}]: ").strip() or default_model
    api_key = getpass.getpass("API key (input hidden): ").strip()
    if not api_key:
        print("No key entered; nothing saved.")
        return 2

    config_dir = Path.home() / ".config" / "maxos"
    config_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(config_dir, 0o700)
    except OSError:
        pass

    config_path = config_dir / "ai.json"
    payload = {
        "provider": provider,
        "base_url": base_url,
        "model": model,
        "api_key": api_key,
    }
    fd = os.open(config_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
        handle.write("\n")
    try:
        os.chmod(config_path, 0o600)
    except OSError:
        pass

    print(f"Saved locally to: {config_path}")
    print("Keep this file private. It is outside the MAX OS Git repository.")
    print("This stores credentials only; API connectivity and the MAX AI service are not implemented yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
