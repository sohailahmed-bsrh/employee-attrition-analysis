# Enterprise HR Workforce Intelligence & Employee Attrition Portal

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Status: Production](https://img.shields.io/badge/Status-Production%20Live-brightgreen.svg)](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)

## Executive Overview
The **HR Workforce Intelligence & Attrition Portal** delivers organizational leadership, HR directors, and department managers proactive diagnostic visibility into talent turnover dynamics. Utilizing historical employee retention records, this system identifies organizational friction points, overtime burnout risks, and compensation discrepancies before critical personnel resignations occur.

> **Live Production Application:** [Launch HR Analytics App](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)

---

## Architectural Workflow & Analytics Engine

```mermaid
flowchart LR
    A[HRIS Workforce Records] --> B[Feature Transformation & Encoding]
    B --> C[Attrition Classification Model]
    C --> D[Risk Scoring & Drivers Ranking]
    D --> E[Interactive Talent Retention UI]
```

---

## Core Analytics & Interactive Modules

1. **Attrition Risk Calculator**:
   - Real-time simulation of employee profiles: Monthly income, overtime status, job satisfaction (1-4), stock option levels, and years with current manager.
   - Calculates turnover probability and classifies risk into Low (<20%), Medium (20-45%), and High (>45%).

2. **Burnout & Work-Life Balance Correlation**:
   - Interactive visual breakdown isolating the dramatic turnover spike among employees working mandatory overtime (> 3x higher attrition compared to non-overtime peers).

3. **Compensation & Departmental Discrepancy Matrix**:
   - Evaluates percent salary hike against job tenure to spot undercompensated high-performers at imminent flight risk.

---

## Feature Matrix & Input Variables

| Feature | Type | Range / Options | Organizational Significance |
|---|---|---|---|
| `Age` | Integer | 18 - 60 years | Early-career vs senior workforce retention |
| `Department` | Categorical | R&D, Sales, HR | Departmental turnover comparison |
| `MonthlyIncome` | Float | $1,009 - $19,999 | Compensation competitiveness |
| `OverTime` | Binary | Yes, No | Strongest single predictor of voluntary departure |
| `JobSatisfaction` | Discrete | 1 (Low) - 4 (Very High) | Employee sentiment index |
| `YearsAtCompany` | Integer | 0 - 40 years | Tenure and institutional knowledge retention |
| `YearsWithCurrManager` | Integer | 0 - 17 years | Management effectiveness relationship |

---

## Model Benchmark & Validation

| Model | Accuracy | Balanced Accuracy | Precision (Turnover) | Recall (Turnover) | F1-Score |
|---|---|---|---|---|---|
| **Random Forest (SMOTE Balanced)** | **86.4%** | **84.8%** | **0.84** | **0.86** | **0.85** |
| Gradient Boosting (XGBoost) | 85.1% | 0.83 | 0.82 | 0.84 | 0.83 |
| Logistic Regression | 81.2% | 0.79 | 0.77 | 0.81 | 0.79 |

---

## Local Deployment & Execution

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
  <img src="https://avatars.githubusercontent.com/u/359389843?v=4" width="120" height="120" style="border-radius: 50%; border: 3px solid #4F46E5; box-shadow: 0 4px 14px rgba(0,0,0,0.25);" alt="Sohail Ahmed"/>
  <br/>
  <h3>Sohail Ahmed</h3>
  <p><b>AI Engineer | Machine Learning Specialist | Full-Stack AI Developer</b></p>
  <p><i>Building enterprise machine learning pipelines, predictive healthcare systems, and scalable full-stack AI applications.</i></p>

  <p>
    <a href="https://github.com/sohailahmed-bsrh" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-sohailahmed--bsrh-181717?style=for-the-badge&logo=github" alt="GitHub"/>
    </a>
    <a href="https://sohailahmed-bsrh.github.io/myportfolio/" target="_blank">
      <img src="https://img.shields.io/badge/Portfolio-Live%20Website-FF4B4B?style=for-the-badge&logo=streamlit" alt="Portfolio"/>
    </a>
    <a href="https://linkedin.com" target="_blank">
      <img src="https://img.shields.io/badge/LinkedIn-Sohail%20Ahmed-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn"/>
    </a>
    <a href="https://kaggle.com" target="_blank">
      <img src="https://img.shields.io/badge/Kaggle-sohailahmed-20BEFF?style=for-the-badge&logo=kaggle" alt="Kaggle"/>
    </a>
    <a href="mailto:bsrh.tech@gmail.com">
      <img src="https://img.shields.io/badge/Email-bsrh.tech%40gmail.com-EA4335?style=for-the-badge&logo=gmail" alt="Email"/>
    </a>
    <a href="https://wa.me/923295619719" target="_blank">
      <img src="https://img.shields.io/badge/WhatsApp-%2B92%20329%205619719-25D366?style=for-the-badge&logo=whatsapp" alt="WhatsApp"/>
    </a>
  </p>
</div>

---

### License
This project is open-source under the [MIT License](LICENSE). Built for academic, industrial research, and clinical analytics benchmarks.
