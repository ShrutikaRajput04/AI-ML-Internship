# Major Project: AI-Based Employee Attrition Prediction System

This educational prototype demonstrates preprocessing, a stratified train/test split, Logistic Regression and Random Forest baselines, model evaluation, model saving, and a Streamlit prediction form.

## Dataset limitation
`data/employee_attrition_sample.csv` is synthetic demonstration data. It is not company-provided, does not represent Mahindra or any employer, and must not be used for real HR decisions. Metrics and predictions are for learning only.

## Setup
Run from the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Add `streamlit` and `joblib` to the existing `requirements.txt`.

## Train and evaluate

```bash
python src/employee_attrition_model.py
```

The script prints accuracy, precision, recall, F1-score, confusion matrix and classification report for both baseline models. It saves the selected model to `models/employee_attrition_model.joblib`.

## Launch demo

```bash
streamlit run app.py
```

Train the model before launching the app.

## Responsible use
A small synthetic dataset cannot establish real-world predictive performance, fairness, or generalisability. Real-world use would require authorised representative data, privacy and bias reviews, and human oversight. This is an internship learning prototype only.
