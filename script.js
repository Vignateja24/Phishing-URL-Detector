
async function scanURL() {
    const url = document.getElementById("url").value.trim();
    const result = document.getElementById("result");

    if (!url) {
        result.innerText = "Please enter a URL first.";
        return;
    }

    result.innerText = "Scanning URL...";

    try {
        const response = await fetch("/check", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        if (!response.ok) {
            result.innerText = data.error || "Scan failed";
            return;
        }

        const heading = document.createElement("h2");
        heading.textContent = data.status;

        const score = document.createElement("p");
        score.textContent = "Risk Score: " + data.score;

        const details = document.createElement("p");
        details.textContent = data.reasons.length
            ? data.reasons.join(" | ")
            : "No obvious warning signs detected.";

        const note = document.createElement("small");
        note.textContent =
            "This basic scanner cannot guarantee website safety.";

        result.replaceChildren(heading, score, details, note);

    } catch (error) {
        result.innerText = "Unable to connect to the server.";
    }
}
