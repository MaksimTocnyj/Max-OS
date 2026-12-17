"""MAX AI gateway. Run behind HTTPS for access beyond localhost."""
import json
import os
import secrets
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOKEN = os.environ.get("MAX_AI_TOKEN", "")
UPSTREAM = os.environ.get("MAX_AI_UPSTREAM", "http://127.0.0.1:11434/api/chat")
MODEL = os.environ.get("MAX_AI_MODEL", "llama3.2")
MAX_BODY = 32768


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def authorized(self):
        supplied = self.headers.get("Authorization", "")
        return secrets.compare_digest(supplied.encode(), ("Bearer " + TOKEN).encode())

    def do_GET(self):
        if not self.authorized():
            return self.reply(401, {"error": "unauthorized"})
        if self.path == "/health":
            return self.reply(200, {"service": "max-ai", "version": "0.1"})
        self.reply(404, {"error": "not found"})

    def do_POST(self):
        if not self.authorized():
            return self.reply(401, {"error": "unauthorized"})
        if self.path != "/v1/chat":
            return self.reply(404, {"error": "not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= MAX_BODY:
                return self.reply(413, {"error": "invalid body size"})
            data = json.loads(self.rfile.read(length))
            message = data.get("message") if isinstance(data, dict) else None
            if not isinstance(message, str) or not message.strip() or len(message) > 8000:
                return self.reply(400, {"error": "invalid message"})
        except (ValueError, UnicodeError):
            return self.reply(400, {"error": "invalid JSON"})
        payload = json.dumps({"model": MODEL, "stream": False, "messages": [
            {"role": "system", "content": "Ты MAX AI — аналитический советник независимой ОС GENE / MAX OS. Отвечай на языке пользователя. Предлагай только проверяемые и обратимые изменения. Не утверждай, что изменил систему. Никогда не генерируй команды для обхода secure boot, Defender, разрешений или термозащиты. Не выполняй код, не применяй мутации и не запрашивай секреты. Учитывай приватность: телеметрия и биометрия доступны только при явном согласии."},
            {"role": "user", "content": message}
        ]}).encode()
        req = urllib.request.Request(UPSTREAM, data=payload,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as response:
                result = json.load(response)
            answer = result["message"]["content"]
            if not isinstance(answer, str):
                raise ValueError("invalid response")
        except (OSError, ValueError, KeyError, TypeError):
            return self.reply(502, {"error": "model unavailable"})
        self.reply(200, {"answer": answer})

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    if len(TOKEN) < 24:
        raise SystemExit("Set MAX_AI_TOKEN to a random secret of at least 24 characters")
    host = os.environ.get("MAX_AI_HOST", "127.0.0.1")
    port = int(os.environ.get("MAX_AI_PORT", "8080"))
    print(f"MAX AI listening on {host}:{port}", flush=True)
    ThreadingHTTPServer((host, port), Handler).serve_forever()
