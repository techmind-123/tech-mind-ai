
const chatBox = document.getElementById("chatBox");
const messageInput = document.getElementById("message");
const sendButton = document.getElementById("sendButton");
const newChatButton = document.getElementById("newChat");

async function sendMessage() {
    const message = messageInput.value.trim();
    if (!message) return;

    const userLine = document.createElement("div");
    userLine.className = "user-message";
    userLine.textContent = message;
    chatBox.appendChild(userLine);

    messageInput.value = "";
    sendButton.disabled = true;
    sendButton.textContent = "Thinking...";

    const loading = document.createElement("div");
    loading.className = "ai-message";
    loading.textContent = "TECH MIND AI is thinking...";
    chatBox.appendChild(loading);

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json().catch(() => ({}));

        loading.textContent =
            data.reply || `Server error: ${response.status}`;

        if (response.ok && data.provider) {
            const providerLabel = document.createElement("div");
            providerLabel.className = "provider-label";
            providerLabel.textContent =
                `⚡ Powered by ${data.provider}`;

            providerLabel.style.fontSize = "12px";
            providerLabel.style.opacity = "0.7";
            providerLabel.style.marginTop = "6px";

            chatBox.appendChild(providerLabel);
        }

    } catch (error) {
        loading.textContent =
            "Network connection failed. Please try again.";
        console.error("Chat error:", error);

    } finally {
        sendButton.disabled = false;
        sendButton.textContent = "Send ➤";
        messageInput.focus();
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}

sendButton.addEventListener("click", sendMessage);

messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

newChatButton.addEventListener("click", function(event) {
    event.preventDefault();

    chatBox.innerHTML = `
        <div class="ai-message">
            Hello! Welcome to TECH MIND AI.
            How can I help you today?
        </div>
    `;
});
