# breast_canser-prediction
This project is a full-stack machine learning web application built using:

Flask (Python) – Backend + API

Support Vector Machine (SVM) – Machine Learning model

HTML, CSS (custom UI), JavaScript – Frontend

Jinja Templates – Rendering dynamic content

In-memory Data Storage – For doctors list

Responsive Dashboard Layout – With sidebar navigation
The application allows users to:

✔ Log in
✔ Access an interactive Dashboard
✔ Enter medical features & get a breast cancer prediction
✔ View doctor listings
✔ Add new doctors dynamically
✔ View partner hospitals list

The SVM model is trained using the Breast Cancer Wisconsin dataset.
🚀 Features
🔍 1. Breast Cancer Prediction (SVM)

Uses 5 tumor features for prediction:

Mean Radius

Mean Texture

Mean Perimeter

Mean Area

Mean Smoothness

Returns:

Prediction → Benign / Malignant

Model Confidence → percentage

👨‍⚕️ 2. Doctors Module

Displays a list of oncology specialists

Add New Doctor button opens a form

Submitting the form adds the doctor instantly

Uses a Flask POST route to append to the list

🏥 3. Hospitals Module

Displays partner hospitals

Includes services & descriptions

🎨 4. Beautiful, modern UI

Sidebar navigation

Responsive design

Smooth user interactions
