const form = document.getElementById("prediction-form");
const message = document.getElementById("form-message");
const emptyResult = document.getElementById("empty-result");
const resultContent = document.getElementById("result-content");
const historyBody = document.getElementById("history-body");

function formatPercent(value) {
  if (value < 0.000001) return "0.0000%";
  return value.toFixed(4) + "%";
}
function showResult(data) {
  emptyResult.hidden = true;
  resultContent.hidden = false;
  document.getElementById("result-x").textContent = data.patients;
  document.getElementById("result-percent").textContent = formatPercent(data.percentage);
  document.getElementById("meter-fill").style.width = Math.min(100, data.percentage) + "%";
  document.getElementById("expected").textContent = Number(data.expected_patients).toFixed(2);
  document.getElementById("deviation").textContent = Number(data.standard_deviation).toFixed(2);
  document.getElementById("result-explain").textContent =
    `For ${data.hospital}, the model estimates a ${formatPercent(data.percentage)} chance of exactly ${data.patients} arrivals per ${data.interval}.`;
}
async function loadHistory() {
  try {
    const response = await fetch("/api/history");
    if (!response.ok) throw new Error("Could not load history");
    const rows = await response.json();
    if (!rows.length) {
      historyBody.innerHTML = '<tr><td colspan="5" class="empty-cell">No predictions yet. Try the calculator above.</td></tr>';
      return;
    }
    historyBody.innerHTML = rows.map(row => `
      <tr><td>${escapeHtml(row.hospital)}</td><td>${Number(row.average_rate).toFixed(2)}</td>
      <td>${row.patients}</td><td>${escapeHtml(row.interval)}</td>
      <td>${formatPercent(row.probability * 100)}</td></tr>`).join("");
  } catch (error) {
    historyBody.innerHTML = '<tr><td colspan="5" class="empty-cell">History is unavailable. Make sure the backend is running.</td></tr>';
  }
}
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({
    "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"
  }[char]));
}
form.addEventListener("submit", async event => {
  event.preventDefault();
  const payload = {
    hospital: document.getElementById("hospital").value.trim(),
    average_rate: Number(document.getElementById("rate").value),
    patients: Number(document.getElementById("patients").value),
    interval: document.getElementById("interval").value
  };
  message.textContent = "Calculating…";
  try {
    const response = await fetch("/api/predict", {
      method: "POST", headers: {"Content-Type":"application/json"}, body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Unable to calculate prediction.");
    showResult(data);
    message.textContent = "Prediction calculated and saved.";
    await loadHistory();
  } catch (error) {
    message.textContent = error.message + " Start the Flask backend and try again.";
  }
});
document.getElementById("clear-history").addEventListener("click", async () => {
  if (!confirm("Clear all saved prediction history?")) return;
  try {
    const response = await fetch("/api/history", {method:"DELETE"});
    if (!response.ok) throw new Error();
    await loadHistory();
    message.textContent = "History cleared.";
  } catch {
    message.textContent = "Could not clear history. Check that the backend is running.";
  }
});
loadHistory();
