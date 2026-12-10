#!/usr/bin/env python3
"""Configure an OpenAI-compatible MAX AI provider without writing secrets to disk."""
from __future__ import annotations

import getpass
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

SERVICE = "maxos-ai"


def ask(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}: ").strip()
    return value or default


def validate_base_url(value: str) -> str:
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError("API URL must be an HTTPS URL, for example https://api.openai.com/v1")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("Do not put credentials, query parameters, or fragments in the API URL")
    return value.rstrip("/")


def check_api(base_url: str, token: str) -> None:
    request = urllib.request.Request(
        base_url + "/models",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/json"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            if response.status != 200:
                raise RuntimeError(f"Provider returned HTTP {response.status}")
            # Read a bounded response; this endpoint is only used as a connectivity check.
            response.read(1024 * 1024)
    except urllib.error.HTTPError as exc:
        detail = exc.read(2048).decode("utf-8", "replace")
        raise RuntimeError(f"Provider rejected the request (HTTP {exc.code}): {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Could not reach provider: {exc.reason}") from exc


def main() -> int:
    print("MAX AI provider setup (OpenAI-compatible API)")
    print("The API token is entered invisibly and stored through your OS keyring.")
    provider = ask("Provider name", "OpenAI")
    base_url = validate_base_url(ask("API base URL", "https://api.openai.com/v1"))
    model = ask("Model ID", "gpt-4.1-mini")
    if not model:
        print("Model ID cannot be empty.", file=sys.stderr)
        return 2

    token = getpass.getpass("API token (input hidden): ").strip()
    if not token:
        print("No token entered.", file=sys.stderr)
        return 2

    print("Checking API connection...")
    try:
        check_api(base_url, token)
    except Exception as exc:
        print(f"Connection check failed: {exc}", file=sys.stderr)
        print("Nothing was saved.", file=sys.stderr)
        return 1

    try:
        import keyring
    except ImportError:
        print("Missing dependency. Install it with: python -m pip install keyring", file=sys.stderr)
        return 2

    account = f"{provider}:{base_url}"
    try:
        keyring.set_password(SERVICE, account, token)
    except Exception as exc:
        print(f"OS keyring could not store the token: {exc}", file=sys.stderr)
        return 1

    config_dir = Path.home() / ".config" / "maxos"
    config_dir.mkdir(parents=True, exist_ok=True)
    config_path = config_dir / "ai.json"
    config = {
        "provider": provider,
        "api_base_url": base_url,
        "model": model,
        "credential_service": SERVICE,
        "credential_account": account,
        "api_style": "openai-compatible",
    }
    temp_path = config_path.with_suffix(".json.tmp")
    temp_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    try:
        os.chmod(temp_path, 0o600)
    except OSError:
        pass
    temp_path.replace(config_path)
    try:
        os.chmod(config_path, 0o600)
    except OSError:
        pass

    print(f"Connected to {provider}.")
    print(f"Non-secret settings saved to: {config_path}")
    print("The token is stored in the operating-system keyring, not in this file.")
    print(f"Selected model: {model}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
