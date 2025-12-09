async function sendMessage() {
    const box = document.getElementById("chatBox");
    const input = document.getElementById("userInput");
    const userText = input.value.trim();
    if (!userText) return;

    box.innerHTML += `<p><b>You:</b> ${userText}</p>`;
    box.innerHTML += `<p><b>Bot:</b> Fetching weather...</p>`;
    box.scrollTop = box.scrollHeight;

    try {
        let res = await fetch(`http://127.0.0.1:8000/weather/${encodeURIComponent(userText)}`);
        let data = await res.json();

        if (data.error) {
            box.innerHTML += `<p><b>Bot:</b> ${data.error}</p>`;
        } else {
            box.innerHTML += `
                <p><b>Bot:</b> Weather in <b>${data.location}</b><br>
                Temperature: ${data.temperature}°C<br>
                Humidity: ${data.humidity}%<br>
                Conditions: ${data.weather}</p>`;
        }
    } catch (err) {
        box.innerHTML += `<p><b>Bot:</b> Network error. Try again.</p>`;
    }

    box.scrollTop = box.scrollHeight;
    input.value = "";
}
