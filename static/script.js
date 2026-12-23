console.log("Verdicta loaded");

document.getElementById("analyze-btn").addEventListener("click", function () {
    const text = document.getElementById("review-input").value;
    const resultArea = document.getElementById("result-area");

    if (text.trim() === "") {
        alert("Please paste some reviews first.");
        return;
    }

    resultArea.classList.remove("hidden");
    resultArea.innerHTML = "<p>Analyzing... (backend coming on Day 3)</p>";
});