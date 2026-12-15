document.addEventListener("DOMContentLoaded", () => {
  const canvas = document.getElementById("priceHistoryChart");
  const dataNode = document.getElementById("price-history-data");
  if (!canvas || !dataNode || typeof Chart === "undefined") return;

  const history = JSON.parse(dataNode.textContent);
  new Chart(canvas, {
    type: "line",
    data: {
      labels: history.map((entry) => entry.date),
      datasets: [{
        label: "Price (₹)",
        data: history.map((entry) => entry.price),
        borderColor: "#7157f6",
        backgroundColor: "rgba(113, 87, 246, .12)",
        borderWidth: 3,
        tension: 0.35,
        pointRadius: 4,
        pointHoverRadius: 6,
        pointBackgroundColor: "#ffffff",
        pointBorderColor: "#7157f6",
        pointBorderWidth: 2,
        fill: true,
      }],
    },
    options: {
      maintainAspectRatio: false,
      plugins: { legend: { display: false }, tooltip: { callbacks: { label: (context) => ` ₹${context.parsed.y.toLocaleString("en-IN")}` } } },
      scales: {
        x: { grid: { display: false }, ticks: { color: "#69758a", font: { family: "Manrope", size: 11 } } },
        y: { grid: { color: "rgba(105, 117, 138, .14)" }, ticks: { color: "#69758a", callback: (value) => `₹${Number(value).toLocaleString("en-IN")}`, font: { family: "Manrope", size: 10 } } },
      },
    },
  });
});
