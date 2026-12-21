import requests

ollamaUrl = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"

def call_llm(messages, tools=None):
    payload = {"model": MODEL, "messages": messages, "stream": False}

    if tools:
        payload["tools"] = tools
    r = requests.post(ollamaUrl, json=payload, timeout=120)
    r.raise_for_status()
    return r.json()["message"]

if __name__ == "__main__":
    reply = call_llm([{"role": "user", "content": "Say hello in one sentence."}])
    print(reply["content"])