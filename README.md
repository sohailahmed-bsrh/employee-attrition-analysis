# 👥 Workforce Intelligence & Employee Attrition Analytics

An enterprise human resources intelligence application built with Python and Streamlit. This project analyzes 1,470 full-time employee records to identify key drivers of organizational turnover, evaluate compensation and commute disparities, and provide a machine learning risk assessment calculator for proactive talent retention.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🌟 Key Features

- **Executive HR Dashboard:** Headcount tracking, turnover rate metrics, compensation benchmarks, and organizational tenure insights.
- **Burnout & Satisfaction Mapping:** Analysis evaluating the direct link between overtime requirements, job satisfaction scores, and turnover frequency.
- **Job Role Vulnerability Matrix:** Detailed turnover breakdown across individual roles (Sales Executives, Lab Technicians, Research Scientists, etc.).
- **Live Turnover Risk Calculator:** Interactive tool allowing HR business partners to enter employee attributes and generate a real-time attrition risk probability gauge with automated intervention playbooks.
- **Model Diagnostic Metrics:** Random Forest Classifier evaluation with ROC-AUC scores, confusion matrices, and feature importance analysis.

---

## 📊 Analytical Insights

1. **Overtime Penalty:** Employees required to work consistent overtime exhibit a turnover rate nearly **300% higher** than peers without mandatory overtime.
2. **Compensation Threshold:** Turnover is heavily concentrated in monthly salary brackets under \$3,500.
3. **Commute Fatigue:** Commute distances exceeding 15 miles significantly elevate resignation probability when coupled with low work-life balance scores.

---

## 💻 Local Setup & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/sohailahmed-bsrh/employee-attrition-analysis.git
   cd employee-attrition-analysis
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

---

## 🚀 Deployment on Streamlit Community Cloud

1. Fork or push this repository to your GitHub account (`https://github.com/sohailahmed-bsrh/employee-attrition-analysis`).
2. Visit [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
3. Click **New app**.
4. Select repository: `sohailahmed-bsrh/employee-attrition-analysis`
5. Branch: `main`
6. Main file path: `app.py`
7. Click **Deploy!**

---

## 👤 Author

**Sohail Ahmed**
- **GitHub:** [@sohailahmed-bsrh](https://github.com/sohailahmed-bsrh)
- **Portfolio:** [https://sohail.devsil.com](https://sohail.devsil.com)
