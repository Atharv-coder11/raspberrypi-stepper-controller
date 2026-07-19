const stepInput = document.getElementById("stepInput");
const speedInput = document.getElementById("speedInput");
const speedValue = document.getElementById("speedValue");
const degreesEl = document.getElementById("degrees");
const stepsEl = document.getElementById("steps");

speedInput.addEventListener("input", () => {
  speedValue.textContent = speedInput.value;
});

async function move(direction) {
  const steps = parseInt(stepInput.value, 10) * direction;
  const speed = parseInt(speedInput.value, 10);
  await fetch("/api/move", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ steps, speed }),
  });
}

async function resetPosition() {
  await fetch("/api/reset", { method: "POST" });
  refreshPosition();
}

async function refreshPosition() {
  const res = await fetch("/api/position");
  const data = await res.json();
  degreesEl.textContent = data.degrees.toFixed(2) + "\u00b0";
  stepsEl.textContent = `${data.steps} steps \u00b7 ${data.revolutions.toFixed(2)} rev`;
}

setInterval(refreshPosition, 500);
refreshPosition();
