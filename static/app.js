async function checkURL() {
    const url = document.getElementById("urlInput").value;
    const result = document.getElementById("result");
    const loading = document.getElementById("loading");

    if (url.trim() === "") {
        result.innerHTML = "⚠️ Please enter a URL";
        result.style.color = "orange";
        return;
    }

    result.innerHTML = "";
    loading.style.display = "block";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();
        loading.style.display = "none";

        if (data.prediction === 1) {
            result.innerHTML = "🚨 Phishing Website Detected";
            result.style.color = "red";
        } else {
            result.innerHTML = "✅ Legitimate Website";
            result.style.color = "green";
        }

    } catch (error) {
        loading.style.display = "none";
        result.innerHTML = "❌ Server error";
        result.style.color = "red";
    }
}
