async function sendMessage() {

    let input = document.getElementById("user-input");
    let message = input.value.trim();

    if (message === "") return;

    let chatBox = document.getElementById("chat-box");

    // User message bubble
    chatBox.innerHTML += `
        <div class="message user-message">${message}</div>
    `;

    input.value = "";

    // Send to backend
    let response = await fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    });

    let data = await response.json();

    // Bot message bubble
    chatBox.innerHTML += `
        <div class="message bot-message">${data.response}</div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;
}

/* Enter key support */
document.addEventListener("DOMContentLoaded", function () {
    document.getElementById("user-input")
        .addEventListener("keydown", function (event) {
            if (event.key === "Enter") {
                sendMessage();
            }
        });
});