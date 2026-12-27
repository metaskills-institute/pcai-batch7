"""Quick smoke test to verify Ollama is running and ready for PCAI labs."""

import httpx

OLLAMA_BASE = "http://localhost:11434"


def main():
    print(f"Checking Ollama at {OLLAMA_BASE} ...")
    try:
        resp = httpx.get(f"{OLLAMA_BASE}/api/tags", timeout=5.0)
        resp.raise_for_status()
        models = [m["name"] for m in resp.json().get("models", [])]
        print(f"OK - Installed models: {models if models else '(none yet - run `ollama pull <model>`)'}")
    except Exception as exc:
        print(f"FAILED - Could not reach Ollama: {exc}")
        return

    if models:
        chosen = models[0]
        print(f"Testing OpenAI-compatible /v1/chat/completions with '{chosen}' ...")
        try:
            r = httpx.post(
                f"{OLLAMA_BASE}/v1/chat/completions",
                json={
                    "model": chosen,
                    "messages": [{"role": "user", "content": "Reply with exactly: READY"}],
                    "max_tokens": 10,
                },
                timeout=30.0,
            )
            r.raise_for_status()
            reply = r.json()["choices"][0]["message"]["content"].strip()
            print(f"OK - Model reply: {reply!r}")
        except Exception as exc:
            print(f"FAILED - Chat completion error: {exc}")


if __name__ == "__main__":
    main()
