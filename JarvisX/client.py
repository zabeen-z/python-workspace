import requests


def ask_ai(question):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": question,
            "stream": False
        },
        timeout=120
    )

    print("HTTP Status:", response.status_code)
    print("Ollama Response:", response.text)

    response.raise_for_status()

    data = response.json()

    if "response" not in data:
        raise Exception(
            f"Ollama did not return a response: {data}"
        )

    return data["response"]


answer = ask_ai("What is Python?")
print("\nAI:", answer)