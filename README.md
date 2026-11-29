# Enterprise HR Workforce Intelligence & Employee Attrition Portal

[![Live Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald?style=flat-square)](LICENSE)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3-orange?style=flat-square&logo=scikit-learn)](https://scikit-learn.org/)
[![Plotly](https://img.shields.io/badge/Analytics-Plotly-indigo?style=flat-square)](https://plotly.com/)

A predictive workforce analytics system evaluating employee churn dynamics, compensation parity, burnout indicators, and departmental retention risks using machine learning classification models.

<p align="center">
  <a href="https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/Launch%20Live%20Streamlit%20Application-D97706?style=for-the-badge&logo=streamlit&logoColor=white" alt="Launch Live Streamlit Application"/>
  </a>
</p>

---

## Machine Learning Pipeline

```mermaid
flowchart TD
    A[HR Information System Data] --> B[Data Preprocessing & Encoding]
    B --> C[SMOTE Class Imbalance Correction]
    C --> D[Model Training: Random Forest & Logistic Regression]
    D --> E[SHAP / Feature Importance Attribution]
    E --> F[Individual Employee Risk Assessment]
    E --> G[Departmental Retention Recommendations]
```

---

## Model Performance Benchmarks

| Evaluation Metric | Random Forest Classifier | Gradient Boosting | Logistic Regression Baseline |
|:---|:---:|:---:|:---:|
| **Accuracy** | 87.4% | 86.8% | 83.1% |
| **Precision (Churn Class)** | 0.81 | 0.78 | 0.69 |
| **Recall (Churn Class)** | 0.74 | 0.72 | 0.65 |
| **ROC-AUC Score** | 0.892 | 0.881 | 0.814 |
| **F1-Score** | 0.77 | 0.75 | 0.67 |

---

## Primary Churn Drivers (Feature Importance)

1. **OverTime Frequency**: Employees logging regular overtime showed a 3.1x higher probability of voluntary departure.
2. **Monthly Income to Role Ratio**: Compensation disparity against median departmental tier acts as the strongest secondary predictor.
3. **Years at Company vs. Promotion Interval**: Lack of career advancement beyond 3 years doubles churn susceptibility.
4. **Distance From Home**: Daily commute exceeding 15 miles correlates strongly with 12-month attrition.

---

## Interactive Capabilities

- **Interactive Employee Churn Simulator**: Input employee age, travel frequency, department, overtime, and monthly income to compute instant churn probability.
- **Departmental Cohort Filter**: Drill down into Sales, R&D, and Human Resources attrition profiles.
- **Attrition Mitigation Playbook**: Automated HR interventions mapped to specific risk scores (e.g., compensation review, hybrid schedule transition).

---

## Local Setup & Reproduction

```bash
git clone https://github.com/sohailahmed-bsrh/employee-attrition-analysis.git
cd employee-attrition-analysis
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
---

## Author & Engineering Profile

<div align="center">
  <img src="https://avatars.githubusercontent.com/u/359389843?v=4" width="115" height="115" style="border-radius: 50%; border: 3px solid #D97706;" alt="Sohail Ahmed"/>
  <br/>
  <h3>Sohail Ahmed</h3>
  <p><strong>AI Engineer | Machine Learning Specialist | Full-Stack AI Developer</strong></p>
  <p>Specialized in predictive analytics, deep neural pipelines, enterprise software, and scalable machine learning systems.</p>

  <p>
    <a href="https://github.com/sohailahmed-bsrh" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-sohailahmed--bsrh-181717?style=flat-square&logo=github" alt="GitHub"/>
    </a>
    <a href="https://sohailahmed-bsrh.github.io/myportfolio/" target="_blank">
      <img src="https://img.shields.io/badge/Portfolio-Live%20Website-0284C7?style=flat-square&logo=google-chrome&logoColor=white" alt="Portfolio"/>
    </a>
    <a href="https://wa.me/923295619719" target="_blank">
      <img src="https://img.shields.io/badge/WhatsApp-%2B92%20329%205619719-25D366?style=flat-square&logo=whatsapp" alt="WhatsApp"/>
    </a>
    <a href="mailto:bsrh.tech@gmail.com">
      <img src="https://img.shields.io/badge/Email-bsrh.tech%40gmail.com-EA4335?style=flat-square&logo=gmail" alt="Email"/>
    </a>
  </p>

  <p>
    <em>Open for collaborative engineering, advanced ML/DL initiatives, and technical leadership roles worldwide.</em>
  </p>
</div>

---

### License
This repository is licensed under the [MIT License](LICENSE) - free for academic, enterprise benchmarking, and commercial deployment.
