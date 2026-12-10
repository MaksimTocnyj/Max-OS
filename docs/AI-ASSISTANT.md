# MAX AI Assistant — system service and API integration

**Status: architecture specification. No live AI provider, network stack, UI, or assistant runtime is implemented yet.**

## Goals

MAX AI is an optional system service that gives MAX OS a conversational assistant. It must be provider-neutral: cloud APIs and local inference engines plug into the same service interface. The AI service is userspace software, never part of the kernel.

## Architecture

```
MAX Shell / MAX Hub / MAX Settings
             |
       MAX AI client API
             |
       MAX AI service
       |      |       |
    Policy  Tools   Conversation
       |      |       |
   Permission broker  Provider adapters
                       |           |
                  HTTPS API    Local model
```

### Components

- **Assistant UI:** chat panel, voice interaction (when microphone and speech services exist), streaming responses, cancel and retry.
- **AI service:** conversation lifecycle, context limits, provider selection, request streaming, cancellation, error handling.
- **Provider adapters:** API-specific implementations behind a stable internal interface. Support configurable endpoints and model IDs; do not assume every vendor has identical request formats.
- **Local inference adapter:** optional local model runtime when hardware resources and a compatible engine are available.
- **Tool broker:** narrow, typed OS actions. The model proposes actions; the broker validates permissions and arguments and executes only approved actions.
- **Credential store:** encrypted API credential storage, never included in .max packages, source control, logs, crash reports, or prompts.
- **Audit and privacy controls:** user-visible connected provider, data disclosure, retention, history deletion, and per-tool permissions.

## Provider/API configuration

Users configure:
- provider/adapter;
- API base URL only for providers that support custom endpoints;
- model identifier;
- API credential stored in the OS credential vault;
- optional organization/project identifier where applicable;
- streaming, timeout, and privacy preferences.

Credentials must be sent only over authenticated TLS to the selected provider. Never put a real key in a config file, environment sample, app manifest, URL, telemetry event, or repository. A provider adapter must validate HTTPS endpoints and avoid leaking credentials across redirects or to untrusted hosts.

## Tool and permission model

The model is not a privileged shell and must never receive unrestricted kernel or root access.

Initial tools should be narrow and typed:
- list/search files within user-approved locations;
- open an installed application by app ID;
- read system status that the user has authorized;
- change a small allowlist of non-sensitive preferences;
- search installed .max packages;
- prepare an install/update action for explicit user confirmation.

Require confirmation immediately before:
- deleting, overwriting, or moving user data;
- installing, removing, or updating software;
- changing security, account, network, or privacy settings;
- sending files or personal data to an external service;
- using microphone, camera, location, or other sensitive sensors.

Never provide an unrestricted terminal, arbitrary code execution, or direct kernel-control tool to the model. Tool outputs are untrusted data; defend against prompt injection in files, web pages, app metadata, and notifications. The policy broker, not the model, makes the final authorization decision.

## Privacy and reliability

- AI is optional; the OS must remain usable with it disabled or offline.
- Clearly show which provider receives prompts and attached context.
- Ask before sharing file contents, screen contents, microphone audio, or other private data.
- Offer conversation history controls and a no-history mode.
- Apply request size limits, timeouts, cancellation, rate limits, and bounded retries.
- Redact secrets from diagnostics and never log raw credentials.
- Do not let provider failure block boot, login, package management, or other core OS functions.

## Stable internal request model (draft)

A provider-neutral request contains:
- protocol version;
- conversation identifier;
- selected model/provider identifier;
- user and assistant messages with explicit content types;
- optional tool declarations from a local allowlist;
- token/output limits and cancellation handle.

A response contains:
- text deltas or a completed message;
- optional structured tool proposal;
- finish reason and provider usage metadata;
- normalized error information.

Provider-specific JSON must remain inside its adapter. The internal MAX AI API must not expose one vendor's wire format as the OS-wide ABI.

## Suggested repository module layout

```
services/max-ai/
  core/                 conversation and request lifecycle
  providers/             cloud API adapters
  local/                 optional local inference adapter
  tools/                 typed tool registry
  policy/                permissions and confirmation broker
  credentials/           secure-store interface
  ui/                    assistant client integration
include/maxos/ai/         versioned public client protocol
docs/AI-ASSISTANT.md     this specification
```

## Implementation milestones

1. Define a versioned local IPC contract and mock provider; no network access.
2. Build a chat client against the mock provider.
3. Add one cloud provider adapter with TLS, streaming, timeouts, and secure credential storage.
4. Implement the permission broker and a read-only file/app search tool.
5. Add confirmation-gated actions and audit UI.
6. Add voice input/output only after permission and audio services exist.
7. Add optional local inference adapter and provider switching.
8. Add automated tests for credential redaction, denied actions, prompt injection, cancellation, malformed provider responses, and network failure.

## Non-goals

- AI is not the kernel and cannot bypass OS permissions.
- MAX OS does not ship with a hard-coded API key.
- API connectivity does not guarantee free usage; provider pricing, quotas, and terms apply.
- No single universal API schema is assumed. Provider adapters are required.

## Current prototype

A host-side setup wizard is available at `tools/max_ai_setup.py`. See [AI-SETUP.md](AI-SETUP.md) for installation and use. It stores credentials in the host OS keyring and is not yet integrated into a MAX OS Settings UI or running MAX AI service.
