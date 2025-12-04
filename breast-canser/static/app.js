// app.js

async function handlePredictionSubmit(event) {
  event.preventDefault();

  const form = event.target;
  const submitBtn = form.querySelector("button[type='submit']");
  const resultBox = document.querySelector("#prediction-result");
  const errorBox = document.querySelector("#prediction-error");

  if (errorBox) errorBox.textContent = "";
  if (resultBox) resultBox.textContent = "";

  const fields = [
    "mean-radius",
    "mean-texture",
    "mean-perimeter",
    "mean-area",
    "mean-smoothness",
  ];

  const values = [];
  for (const id of fields) {
    const input = document.querySelector(`#${id}`);
    const val = parseFloat(input.value);
    if (isNaN(val)) {
      if (errorBox) {
        errorBox.textContent = "Please fill all fields with valid numbers.";
      }
      return;
    }
    values.push(val);
  }

  try {
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = "Predicting...";
    }

    const response = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ features: values }),
    });

    if (!response.ok) throw new Error("Server error");

    const data = await response.json();
    if (resultBox) {
      resultBox.innerHTML = `
        <div><strong>Prediction:</strong> ${data.prediction}</div>
        <div><strong>Confidence:</strong> ${data.confidence}%</div>
      `;
    }
  } catch (err) {
    if (errorBox) {
      errorBox.textContent =
        "Failed to get prediction. Make sure the backend is running.";
    }
  } finally {
    if (submitBtn) {
      submitBtn.disabled = false;
      submitBtn.textContent = "Predict";
    }
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const predictionForm = document.querySelector("#prediction-form");
  if (predictionForm) {
    predictionForm.addEventListener("submit", handlePredictionSubmit);
  }
  // app.js

// --- Prediction form (dashboard) ---
async function handlePredictionSubmit(event) {
  event.preventDefault();

  const form = event.target;
  const submitBtn = form.querySelector("button[type='submit']");
  const resultBox = document.querySelector("#prediction-result");
  const errorBox = document.querySelector("#prediction-error");

  if (errorBox) errorBox.textContent = "";
  if (resultBox) resultBox.textContent = "";

  const fields = [
    "mean-radius",
    "mean-texture",
    "mean-perimeter",
    "mean-area",
    "mean-smoothness",
  ];

  const values = [];
  for (const id of fields) {
    const input = document.querySelector(`#${id}`);
    if (!input) continue;
    const val = parseFloat(input.value);
    if (isNaN(val)) {
      if (errorBox) {
        errorBox.textContent = "Please fill all fields with valid numbers.";
      }
      return;
    }
    values.push(val);
  }

  try {
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = "Predicting...";
    }

    const response = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ features: values }),
    });

    if (!response.ok) throw new Error("Server error");

    const data = await response.json();
    if (resultBox) {
      resultBox.innerHTML = `
        <div><strong>Prediction:</strong> ${data.prediction}</div>
        <div><strong>Confidence:</strong> ${data.confidence}%</div>
      `;
    }
  } catch (err) {
    if (errorBox) {
      errorBox.textContent =
        "Failed to get prediction. Make sure the backend is running.";
    }
  } finally {
    if (submitBtn) {
      submitBtn.disabled = false;
      submitBtn.textContent = "Predict";
    }
  }
}

// --- Add Doctor form toggle (doctors page) ---
function setupAddDoctorToggle() {
  const toggleBtn = document.querySelector("#toggle-add-doctor");
  const panel = document.querySelector("#add-doctor-panel");
  if (!toggleBtn || !panel) return;

  // Start hidden
  panel.style.display = "none";

  toggleBtn.addEventListener("click", () => {
    panel.style.display =
      panel.style.display === "none" || panel.style.display === ""
        ? "block"
        : "none";
  });
}

document.addEventListener("DOMContentLoaded", () => {
  const predictionForm = document.querySelector("#prediction-form");
  if (predictionForm) {
    predictionForm.addEventListener("submit", handlePredictionSubmit);
  }

  setupAddDoctorToggle();
});

});
