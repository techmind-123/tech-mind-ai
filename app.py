from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>TECH MIND AI</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background: #101827;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 20px;
            }
            #chat {
                max-width: 500px;
                margin: auto;
                background: #1e293b;
                padding: 15px;
                border-radius: 12px;
                min-height: 250px;
                text-align: left;
            }
            input {
                padding: 12px;
                width: 65%;
                margin-top: 15px;
            }
            button {
                padding: 12px;
                background: #00c896;
                border: none;
                cursor: pointer;
            }
        </style>
    </head>
    <body>
        <h1>TECH MIND AI</h1>
        <p>Your personal tech chatbot</p>
        <div id="chat">
            <p><b>AI:</b> Hello! Welcome to TECH MIND AI.</p>
        </div>
        <input id="message" placeholder="Ask me something...">
        <button onclick="sendMessage()">Send</button>

        <script>
        async function sendMessage() {
            const input = document.getElementById("message");
            const chat = document.getElementById("chat");
            const message = input.value.trim();

            if (!message) return;

            const userLine = document.createElement("p");
            userLine.textContent = "You: " + message;
            chat.appendChild(userLine);
            input.value = "";

            try {
                const response = await fetch("/chat", {
                    method: "POST",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({message: message})
                });

                const data = await response.json();
                const aiLine = document.createElement("p");
                aiLine.textContent = "AI: " + data.reply;
                chat.appendChild(aiLine);
            } catch (error) {
                const errorLine = document.createElement("p");
                errorLine.textContent = "AI: Connection error.";
                chat.appendChild(errorLine);
            }
        }

        document.getElementById("message").addEventListener("keydown", function(event) {
            if (event.key === "Enter") sendMessage();
        });
        </script>
    </body>
    </html>
    """

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json.get("message", "").lower()

    if "hello" in message or "hi" in message:
        reply = "Hello! Welcome to TECH MIND AI."
    elif "who are you" in message:
        reply = "I am TECH MIND AI, your beginner-friendly tech assistant."
    elif "python" in message:
        reply = "Python is a programming language used for AI, automation and websites."
    elif "termux" in message:
        reply = "Termux lets you use Linux command-line tools on Android."
    elif "cybersecurity" in message:
        reply = "Cybersecurity is the practice of protecting computers and networks."
    elif "help" in message:
        reply = "Try asking me about Python, Termux or cybersecurity."
    else:
        reply = "I am still learning. Try asking me about technology!"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
