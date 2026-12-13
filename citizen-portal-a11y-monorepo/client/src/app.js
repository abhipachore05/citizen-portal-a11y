const API_URL = "http://127.0.0.1:5000/api/feedback";

document.getElementById("feedback-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const statusBox = document.getElementById("status");

  const payload = {
    title: document.getElementById("title").value.trim(),
    category: document.getElementById("category").value,
    description: document.getElementById("description").value.trim()
  };

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const result = await response.json();

    if (response.ok) {
      statusBox.style.color = "#146c43";
      statusBox.textContent = `Saved issue #${result.id}: ${result.title}`;
      event.target.reset();
    } else {
      statusBox.style.color = "#b02a37";
      statusBox.textContent = `Error: ${result.error}`;
    }
  } catch (err) {
    statusBox.style.color = "#b02a37";
    statusBox.textContent = "Could not connect to server. Make sure server/src/app.py is running.";
  }
});
