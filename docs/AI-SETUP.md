# MAX AI setup tool (early host-side prototype)

This repository now includes `tools/max_ai_setup.py`, an early setup wizard for OpenAI-compatible API providers.

## Where to enter the API token

Run the setup tool in a terminal:

```sh
python -m pip install keyring
python tools/max_ai_setup.py
```

It asks for provider name, HTTPS API base URL, model ID, and API token. Token input is hidden. The tool checks connectivity with the provider's `GET /models` endpoint before saving anything.

- Default endpoint: `https://api.openai.com/v1`
- The token is stored through the host operating system's keyring using the Python `keyring` package.
- Non-secret settings are stored in `~/.config/maxos/ai.json` with restrictive file permissions where supported.
- The token is not written to this repository or the JSON settings file.

## Compatibility and limitations

This is a **host-side developer prototype**, not yet a screen inside MAX OS. MAX OS does not yet have a bootable userspace, Settings application, network stack, credential vault, or MAX AI service. The setup tool supports providers that implement the OpenAI-compatible bearer-token `/models` endpoint. A provider with a different API needs its own adapter.

The model ID is saved as selected by the user; the connectivity check does not guarantee that the selected model is enabled for the account. Do not commit credentials or share terminal output containing secrets. If a token was exposed, revoke it with the provider.

## Next integration steps

1. Add a native MAX credential-vault service.
2. Define versioned local IPC for MAX AI.
3. Build the MAX Settings screen and bind its password field to the credential-vault API.
4. Add provider-specific adapters and a real chat request.
5. Add tests for key redaction, invalid credentials, network errors, and keyring failures.
