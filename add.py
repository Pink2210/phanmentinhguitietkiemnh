
function calculateInterest() {
    const principalInput = document.getElementById("principal").value;
    const termInput = document.getElementById("term").value;
    const rateInput = document.getElementById("rate").value;

    const principal = Number(principalInput);
    const term = Number(termInput);
    const unit = Number(document.getElementById("unit").value);
    const rate = Number(rateInput) / 100;
    const method = document.getElementById("method").value;
    const frequency = Number(document.getElementById("frequency").value);

    // Validate input
    if (
        principalInput.trim() === "" ||
        termInput.trim() === "" ||
        rateInput.trim() === "" ||
        !Number.isFinite(principal) ||
        !Number.isFinite(term) ||
        !Number.isFinite(rate) ||
        principal <= 0 ||
        term <= 0 ||
        rate < 0 ||
        ![12, 4, 2, 1].includes(frequency)
    ) {
        alert("Please enter valid information!");
        return;
    }

    // Convert term to years
    const years = term / unit;

    let totalMoney;
    let interest;

    if (method === "simple") {
        // Simple interest
        interest = principal * rate * years;
        totalMoney = principal + interest;

    } else {
        // Compound interest
        totalMoney = principal *
            Math.pow(1 + rate / frequency, frequency * years);

        interest = totalMoney - principal;
    }

    // Display results
    document.getElementById("interest").innerText =
        Math.round(interest).toLocaleString("vi-VN") + " VNĐ";

    document.getElementById("receive").innerText =
        Math.round(totalMoney).toLocaleString("vi-VN") + " VNĐ";
}
