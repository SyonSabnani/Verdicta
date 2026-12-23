document.getElementById("analyze-btn").addEventListener("click", async function () {
    const text = document.getElementById("review-input").value;
    const resultArea = document.getElementById("result-area");

    if (text.trim() === "") {
        alert("Please paste some reviews first.");
        return;
    }

    resultArea.classList.remove("hidden");
    resultArea.innerHTML = "<p>Analyzing...</p>";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ reviews: text })
        });

        const data = await response.json();

        if (!response.ok) {
            resultArea.innerHTML = `<p style="color:#f87171;">${data.error || "Something went wrong"}</p>`;
            return;
        }

        // Render result
        resultArea.innerHTML = `
            <div class="result-grid">
                <div class="stat-box">
                    <span class="stat-value">${data.total_reviews}</span>
                    <span class="stat-label">Total Reviews</span>
                </div>
                <div class="stat-box">
                    <span class="stat-value" style="color:#10b981;">${data.positive_pct}%</span>
                    <span class="stat-label">Positive</span>
                </div>
                <div class="stat-box">
                    <span class="stat-value" style="color:#f87171;">${data.negative_pct}%</span>
                    <span class="stat-label">Negative</span>
                </div>
                <div class="stat-box">
                    <span class="stat-value" style="color:#94a3b8;">${data.neutral_pct}%</span>
                    <span class="stat-label">Neutral</span>
                </div>
            </div>

            <div class="lists-grid">
                <div class="list-box">
                    <h3>Top 5 Good Things</h3>
                    <ul>
                        ${data.top_good.map(w => `<li>${w[0]} <span>(${w[1]})</span></li>`).join("")}
                    </ul>
                </div>
                <div class="list-box">
                    <h3>Top 5 Complaints</h3>
                    <ul>
                        ${data.top_bad.map(w => `<li>${w[0]} <span>(${w[1]})</span></li>`).join("")}
                    </ul>
                </div>
            </div>
        `;
    } catch (err) {
        resultArea.innerHTML = "<p style='color:#f87171;'>Error connecting to server.</p>";
    }
});