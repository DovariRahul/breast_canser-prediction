import os

import joblib
import numpy as np
from flask import Flask, jsonify, redirect, render_template, request, url_for
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

app = Flask(__name__)

MODEL_PATH = "svm_breast_cancer.joblib"
SCALER_PATH = "scaler.joblib"
FEATURE_INDICES = [0, 1, 2, 3, 4]  # 5 features used by the form

# ---------- DOCTORS DATA (in-memory) ----------

DOCTORS = [
    {
        "name": "Dr. Ananya Rao",
        "specialization": "Medical Oncologist",
        "hospital": "City Care Hospital",
        "experience": "12 years",
        "contact": "ananya.rao@citycare.com",
    },
    {
        "name": "Dr. Rohan Mehta",
        "specialization": "Surgical Oncologist",
        "hospital": "Metro Oncology Center",
        "experience": "15 years",
        "contact": "rohan.mehta@metrooncology.com",
    },
    {
        "name": "Dr. Neha Sharma",
        "specialization": "Radiation Oncologist",
        "hospital": "Sunrise Hospital",
        "experience": "9 years",
        "contact": "neha.sharma@sunrise.com",
    },
    {
        "name": "Dr. Karthik Iyer",
        "specialization": "Breast Cancer Specialist",
        "hospital": "Global Health Institute",
        "experience": "11 years",
        "contact": "karthik.iyer@ghi.org",
    },
]


def train_and_save_model():
    data = load_breast_cancer()
    X = data.data[:, FEATURE_INDICES]
    y = data.target

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)

    param_grid = {
        "C": [0.1, 1, 10],
        "gamma": [1, 0.1, 0.01],
        "kernel": ["rbf"],
    }

    grid = GridSearchCV(
        SVC(probability=True, random_state=42),
        param_grid,
        cv=5,
        n_jobs=-1,
        refit=True,
    )
    grid.fit(X_train_scaled, y_train)

    best_model = grid.best_estimator_
    joblib.dump(best_model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    print("Model and scaler saved.")


def load_model_and_scaler():
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler


# ---------- PAGE ROUTES ----------

@app.route("/")
def home():
    # Default: go to login
    return redirect(url_for("login_page"))


@app.route("/login")
def login_page():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard_page():
    return render_template("dashboard.html")


@app.route("/doctors", methods=["GET", "POST"])
def doctors_page():
    if request.method == "POST":
        # Read form fields
        name = request.form.get("name", "").strip()
        specialization = request.form.get("specialization", "").strip()
        hospital = request.form.get("hospital", "").strip()
        experience = request.form.get("experience", "").strip()
        contact = request.form.get("contact", "").strip()

        # Basic validation – require at least name, specialization, hospital
        if name and specialization and hospital:
            DOCTORS.append(
                {
                    "name": name,
                    "specialization": specialization or "N/A",
                    "hospital": hospital or "N/A",
                    "experience": experience or "N/A",
                    "contact": contact or "N/A",
                }
            )

        # Redirect to avoid resubmission on refresh
        return redirect(url_for("doctors_page"))

    # GET → render page with current doctor list
    return render_template("doctors.html", doctors=DOCTORS)


@app.route("/hospitals")
def hospitals_page():
    return render_template("hospitals.html")


# ---------- API ROUTE ----------

@app.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json()
    if not data or "features" not in data:
        return jsonify({"error": "No features provided"}), 400

    features = data["features"]
    if len(features) != len(FEATURE_INDICES):
        return jsonify(
            {"error": f"Exactly {len(FEATURE_INDICES)} features required"}
        ), 400

    model, scaler = load_model_and_scaler()
    X = np.array(features).reshape(1, -1)
    X_scaled = scaler.transform(X)

    proba = model.predict_proba(X_scaled)[0]
    pred = model.predict(X_scaled)[0]

    label = "Benign" if pred == 1 else "Malignant"
    confidence = float(max(proba))

    return jsonify({"prediction": label, "confidence": round(confidence * 100, 2)})


if __name__ == "__main__":
    # Train model only once
    if not (os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH)):
        train_and_save_model()
    app.run(debug=True)
