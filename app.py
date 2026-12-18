
import os
import requests
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

GEMINI_MODEL = "gemini-3.5-flash-lite"
GROQ_MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = (
    "You are TECH MIND AI, a helpful and friendly technology assistant. "
    "Explain things clearly and help users learn."
)


def ask_gemini(message, api_key):
    url = (
        "https://generativelanguage.googleapis.com/"
        f"v1beta/models/{GEMINI_MODEL}:generateContent"
    )

    response = requests.post(
        url,
        headers={"x-goog-api-key": api_key},
        json={
            "systemInstruction": {
                "parts": [{"text": SYSTEM_PROMPT}]
            },
            "contents": [{
                "parts": [{"text": message}]
            }]
        },
        timeout=45
    )

    if response.status_code != 200:
        raise RuntimeError(f"Gemini HTTP {response.status_code}")

    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


def ask_groq(message, api_key):
    url = "https://api.groq.com/openai/v1/chat/completions"

    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": GROQ_MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message}
            ]
        },
        timeout=45
    )

    if response.status_code != 200:
        raise RuntimeError(f"Groq HTTP {response.status_code}")

    data = response.json()
    return data["choices"][0]["message"]["content"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()

    if not message:
        return jsonify({"reply": "Please enter a message."}), 400

    gemini_key = os.getenv("GEMINI_API_KEY")
    groq_key = os.getenv("GROQ_API_KEY")

    if gemini_key:
        try:
            reply = ask_gemini(message, gemini_key)
            print("Response provider: Gemini")
            return jsonify({
                "reply": reply,
                "provider": "Gemini"
            })
        except Exception as error:
            print("Gemini failed:", str(error))

    if groq_key:
        try:
            reply = ask_groq(message, groq_key)
            print("Response provider: Groq")
            return jsonify({
                "reply": reply,
                "provider": "Groq"
            })
        except Exception as error:
            print("Groq failed:", str(error))

    return jsonify({
        "reply": "Both AI providers are temporarily unavailable. Please try again."
    }), 503


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
