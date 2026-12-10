# MAX AI API key setup (developer preview)

## Where to enter the key now

The graphical MAX OS Settings app does not exist yet, so there is no in-OS
API-key field to open. For development on a Linux/macOS machine (or another
environment with Python 3), use the local setup wizard:

```bash
python3 tools/maxai_setup.py
```

Choose a provider, enter its API base URL and model, then paste the API key
at the hidden prompt. The key is not echoed to the terminal.

The wizard writes the configuration to:

- Linux/macOS: `~/.config/maxos/ai.json`

It attempts to restrict the directory to owner-only access (0700) and the
file to owner read/write (0600). The file is outside this repository and must
never be committed, uploaded, or shared.

## Current limitations

This is a developer-side credential setup utility only. It does not yet
connect to an AI API, validate the key, or integrate with a running MAX OS
service. The native graphical flow planned for the OS is:

**MAX Settings → MAX AI → Provider → API Key → Test connection → Save**

The future MAX AI service must read credentials from a platform secure
storage facility (such as the OS keychain/keystore), not from a committed
configuration file. API requests should be made by the service, with explicit
user consent for tools that modify files, install software, or change settings.

## Supported presets

- OpenAI: OpenAI API-compatible endpoint preset.
- Gemini: Gemini OpenAI-compatible endpoint preset.
- Anthropic: API base URL preset; request adapter still needs implementation.
- Custom: user-supplied endpoint and model.

Provider compatibility is not guaranteed until the corresponding API adapters
and connection tests are implemented.
