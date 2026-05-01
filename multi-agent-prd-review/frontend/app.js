async function submitReview() {
    const prd = document.getElementById("prdInput").value;

    const response = await fetch("http://127.0.0.1:5000/review", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ prd })
    });

    const data = await response.json();

    document.getElementById("result").innerText = data.report;
}
