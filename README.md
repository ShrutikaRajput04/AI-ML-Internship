# AI/ML Development Environment Setup, Python Foundations & Data Exploration

## Mini Project: Student Performance Data Explorer

This repository contains datasets, reusable Python scripts, Jupyter notebooks, visualizations, screenshots, and an EDA report.

### Dataset notes
- `student_performance.csv`: synthetic student demonstration data.
- `iris.csv`: Iris dataset distributed with scikit-learn.
- `employee_attrition_sample.csv`: synthetic employee demonstration data for initial EDA only.
- `student_performance_cleaned.csv`: duplicates removed and missing Science scores filled with the median.

### Run
Python 3.12 or later:
```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python src/student_performance_eda.py
python src/iris_eda.py
python src/employee_attrition_eda.py
jupyter notebook
```

Employee attrition is explored only; no predictive model is trained in Task 1.

## Major Project: AI-Based Employee Attrition Prediction System

### Task 1 Progress

- Created the project repository and folder structure.
- Configured Git version control.
- Added the employee attrition dataset.
- Performed initial Exploratory Data Analysis (EDA).
- Identified missing values and explored attrition distribution.
- Documented initial observations.

### Current Scope

Task 1 focuses on environment setup, dataset exploration,
and documentation. No predictive model has been trained.
