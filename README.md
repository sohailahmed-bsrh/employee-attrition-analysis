# Enterprise HR Workforce Intelligence & Attrition Predictor

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Status: Production](https://img.shields.io/badge/Status-Production%20Live-brightgreen.svg)](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)

## Executive Overview
A strategic human resource management analytics suite engineered to assess employee attrition risk, analyze workplace factors, and support talent retention.

🔗 **Live Public Application:** [https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)

---

## Key Features & Analytics Capabilities
- **Executive**: Executive HR Dashboard providing workforce turnover rates and departmental breakdowns.
- **Roles**: Roles & Career Dynamics measuring promotion velocity, commute distance, and tenure.
- **Live**: Live Employee Attrition Risk Calculator generating individual retention risk profiles.
- **Predictive**: Predictive Diagnostics showcasing model feature importance and risk thresholds.
- **Talent**: Talent Retention Strategy framework targeting overtime mitigation and career mobility.

---

## Dataset & Model Specifications

- **Dataset Description:** IBM HR Analytics Attrition dataset (1,470 employee records, 35 attributes tracking job satisfaction, commute distance, compensation, and work-life balance).
- **Model Architecture & Methodology:** Predictive classification engine analyzing turnover probability using Random Forest with dynamic feature importance ranking.
- **Interface & Framework:** Built with Python, Streamlit, Plotly Express, and Scikit-Learn / Ultralytics.

---

## Local Setup & Installation

To run this application locally on your workstation:

```bash
# 1. Clone repository
git clone https://github.com/sohailahmed-bsrh/employee-attrition-analysis.git
cd employee-attrition-analysis

# 2. Create and activate virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Streamlit application
streamlit run app.py
```

The application will launch in your browser at `http://localhost:8501`.

---

## Cloud Deployment

This repository is optimized for deployment on **Streamlit Community Cloud**:
- **Main file path:** `app.py`
- **Branch:** `main`
- **Python version:** 3.10+
- **Live Deployment URL:** [https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/](https://sohailahmed-bsrh-employee-attrition-analysis-app-jxme9r.streamlit.app/)

---

## Author & Engineering Attribution

**Sohail Ahmed**  
AI & Data Science Engineer  
- **GitHub:** [@sohailahmed-bsrh](https://github.com/sohailahmed-bsrh)  
- **Portfolio:** [sohailahmed.devsil.com](https://sohailahmed.devsil.com)  
- **LinkedIn:** [sohail-ahmed-bsrh](https://linkedin.com/in/sohail-ahmed-bsrh)
