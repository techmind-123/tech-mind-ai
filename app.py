
import os
import requests
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

MODEL = "gemini-3.5-flash-lite"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()

    if not message:
        return jsonify({"reply": "Please enter a message."}), 400

    api_key = os.getenv("GEMINI_API_KEY")

    print("CHAT API KEY AVAILABLE:", bool(api_key))

    if not api_key:
        return jsonify({
            "reply": "Gemini API key is missing."
        }), 500

    url = (
        "https://generativelanguage.googleapis.com/"
        f"v1beta/models/{MODEL}:generateContent"
    )

    try:
        response = requests.post(
            url,
            headers={"x-goog-api-key": api_key},
            json={
                "systemInstruction": {
                    "parts": [{
                        "text": (
                            "You are TECH MIND AI, a helpful and "
                            "friendly technology assistant. "
                            "Explain things clearly and help users learn."
                        )
                    }]
                },
                "contents": [{
                    "parts": [{"text": message}]
                }]
            },
            timeout=60
        )

        data = response.json()

        if response.status_code != 200:
            print("Gemini error:", data)
            return jsonify({
                "reply": "Gemini connection failed. Check the API configuration."
            }), 502

        reply = data["candidates"][0]["content"]["parts"][0]["text"]

        return jsonify({"reply": reply})

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)
        return jsonify({
            "reply": "Network connection error."
        }), 503

    except (KeyError, IndexError, TypeError):
        return jsonify({
            "reply": "Gemini returned an unexpected response."
        }), 502


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
