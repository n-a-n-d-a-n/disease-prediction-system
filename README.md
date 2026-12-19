# 🏥 Disease Prediction System using Machine Learning

> Predict diseases from symptoms using a trained Random Forest model, served via a Flask web application.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-black?style=flat-square&logo=flask)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?style=flat-square&logo=scikit-learn)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**[🔗 Live Demo](https://disease-prediction-system-arl6.onrender.com)** · **[📁 Repository](https://github.com/n-a-n-d-a-n/disease-prediction-system)**

---

## 📌 Overview

This system takes symptom inputs from a user and predicts the most likely disease using a machine learning model trained on a labeled symptom-disease dataset. It features a full-stack Flask web application with interactive HTML pages, a REST API for predictions, and an email notification system for user contact.

---

## ✨ Features

- **Symptom-based disease prediction** powered by a Random Forest classifier
- **Interactive web UI** with multiple pages (Home, Dashboard, About, Contact)
- **REST API** - `/predict` and `/symptoms` endpoints for programmatic access
- **CORS-enabled** for external frontend integration
- **Email notification system** - auto-acknowledgment to users + admin alerts on contact form submission
- **Multiple ML models benchmarked** - Random Forest, Decision Tree, SVM, Logistic Regression, XGBoost

---

## Repository guide

- `predict_logic.py` serves the web interface and prediction API. `base_app.py` and `endpoint.py` are early examples with placeholder responses.
- `data/` contains the source CSV files and prepared splits. Both the notebook and training code read `data/Training.csv` from the repository root.
- `disease_prediction/` contains the training pipeline. `outputs/` holds model files, evaluation plots and class mappings.
- `docs/` contains the report, presentation and [model comparison](docs/models_comparison.md).
- `templates/` and `static/` contain the interface. `streamlit_app.py` is an optional client.

## Evaluation

This is a classroom classification exercise. The reported scores describe this dataset only and do not establish clinical accuracy. The 4,920 training rows contain only 304 distinct symptom patterns after removing the target and empty columns. A random row split can put identical inputs on both sides. For a stronger evaluation, group by symptom pattern before splitting and report performance on unseen groups.

Reproduce the counts from the repository root after installing dependencies.

```python
import pandas as pd

features = pd.read_csv("data/Training.csv").dropna(axis=1, how="all").drop(columns=["prognosis"])
print(features.shape, len(features.drop_duplicates()))  # (4920, 132) 304
```

### Benchmark Results

All models were evaluated on the symptom-disease dataset:

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Random Forest | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| Decision Tree | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| Logistic Regression | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| SVM | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| XGBoost | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |

See the [recorded metrics](outputs/model_comparison.csv) for cross-validation means and standard deviations.

---

## Run locally

From the repository root, use Python 3.11 (as pinned in `.python-version`) or 3.12 and activate a fresh virtual environment.

Create the environment with `python -m venv .venv`. Activate it with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then run

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m flask --app predict_logic run --host 127.0.0.1
```

Open http://127.0.0.1:5000/. Only load model files from a trusted checkout. The tests use a substitute model and check feature ordering, missing features and unavailable-model handling.

## API

Call `GET /symptoms` for the accepted column names. Send a JSON object such as `{"itching": 1, "skin_rash": 1}` to `POST /predict`. Omitted features default to zero. A successful response includes the normalized `input` and the model's `prediction`. Use synthetic inputs only.
