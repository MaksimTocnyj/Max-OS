# MAX AI Gateway 0.1

Python 3 standard library gateway for an Ollama-compatible /api/chat model server. This is a separate development service, not a model trained by MAX OS. It does not yet connect to the Android launcher.

## Start

Install and start Ollama separately and download a model, for example `ollama pull llama3.2`. From the repository root:

```sh
export MAX_AI_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
export MAX_AI_MODEL=llama3.2
python3 services/max-ai/server.py
```

The token is a local gateway credential, not an OpenAI API key. Keep it private. The default listener is 127.0.0.1:8080; the model endpoint defaults to http://127.0.0.1:11434/api/chat. Override with MAX_AI_UPSTREAM, MAX_AI_HOST and MAX_AI_PORT as needed.

## API

GET /health and POST /v1/chat require Authorization: Bearer <token>. Chat accepts JSON `{"message":"Привет"}` and returns `{"answer":"..."}`. Each request is independent. Health checks the gateway, not the model.

For a phone, localhost refers to the phone itself. Use a properly secured HTTPS reverse proxy or private authenticated tunnel to the computer. Do not expose this development server directly to the internet. Production needs TLS, rate limits, user authentication and operational monitoring. Never commit tokens or embed them in APKs.
