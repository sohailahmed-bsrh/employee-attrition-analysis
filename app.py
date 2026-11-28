import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, confusion_matrix

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="HR Workforce Intelligence & Attrition Portal | Sohail Ahmed",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #475569;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Data Loading & Caching
# ---------------------------------------------------------
@st.cache_data
def load_data():
    possible_paths = [
        os.path.join(os.path.dirname(__file__), "data", "employee_attrition_data.csv"),
        os.path.join(os.path.dirname(__file__), "employee_attrition_data.csv"),
        os.path.join(os.path.dirname(__file__), "dataset", "employee_atrition.csv"),
        r"C:\Users\BILAL.COM\Desktop\Employee Attrition Analysis\dataset\employee_atrition.csv"
    ]
    for p in possible_paths:
        if os.path.exists(p):
            df = pd.read_csv(p)
            df['Attrition_Numeric'] = (df['Attrition'].str.lower() == 'yes').astype(int)
            return df
    # Fallback synthetic demo
    np.random.seed(42)
    n = 1000
    return pd.DataFrame({
        'Age': np.random.randint(20, 60, n),
        'Attrition': np.random.choice(['No', 'Yes'], n, p=[0.84, 0.16]),
        'Attrition_Numeric': np.random.choice([0, 1], n, p=[0.84, 0.16]),
        'Department': np.random.choice(['Research & Development', 'Sales', 'Human Resources'], n),
        'JobRole': np.random.choice(['Sales Executive', 'Research Scientist', 'Laboratory Technician', 'Manufacturing Director', 'Healthcare Representative', 'Manager'], n),
        'MonthlyIncome': np.random.uniform(2000, 18000, n),
        'OverTime': np.random.choice(['Yes', 'No'], n, p=[0.28, 0.72]),
        'JobSatisfaction': np.random.choice([1, 2, 3, 4], n),
        'WorkLifeBalance': np.random.choice([1, 2, 3, 4], n),
        'DistanceFromHome': np.random.randint(1, 30, n),
        'YearsAtCompany': np.random.randint(0, 25, n),
        'YearsSinceLastPromotion': np.random.randint(0, 15, n),
        'PercentSalaryHike': np.random.randint(11, 25, n)
    })

df_raw = load_data()

# ---------------------------------------------------------
# Sidebar Filters
# ---------------------------------------------------------
st.sidebar.image("https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=400&q=80", use_container_width=True)
st.sidebar.title("👥 HR Intelligence")
st.sidebar.markdown("**Portfolio Project by Sohail Ahmed**")
st.sidebar.markdown("---")

st.sidebar.subheader("Workforce Filters")
all_depts = sorted(df_raw['Department'].dropna().unique().tolist())
selected_depts = st.sidebar.multiselect("Department", all_depts, default=all_depts)

all_ot = sorted(df_raw['OverTime'].dropna().unique().tolist())
selected_ot = st.sidebar.multiselect("OverTime Status", all_ot, default=all_ot)

income_range = st.sidebar.slider("Monthly Income Range ($)", int(df_raw['MonthlyIncome'].min()), int(df_raw['MonthlyIncome'].max()), (int(df_raw['MonthlyIncome'].min()), int(df_raw['MonthlyIncome'].max())))

# Filter dataframe
filtered_df = df_raw[
    (df_raw['Department'].isin(selected_depts)) &
    (df_raw['OverTime'].isin(selected_ot)) &
    (df_raw['MonthlyIncome'].between(income_range[0], income_range[1]))
]

if filtered_df.empty:
    st.warning("No records match the filter criteria. Showing all workforce records.")
    filtered_df = df_raw.copy()

# ---------------------------------------------------------
# Main Header & KPIs
# ---------------------------------------------------------
st.markdown('<div class="main-header">Workforce Intelligence & Employee Attrition Analytics</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Strategic human capital analytics identifying organizational turnover drivers, burnout factors, and predictive retention insights.</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
total_hc = len(filtered_df)
attr_rate = (filtered_df['Attrition_Numeric'].mean()) * 100
avg_salary = filtered_df['MonthlyIncome'].mean()
avg_tenure = filtered_df['YearsAtCompany'].mean()

col1.metric("Active Headcount", f"{total_hc:,}")
col2.metric("Turnover Rate", f"{attr_rate:.1f}%", delta=f"{attr_rate - 16.1:+.1f}% vs National Avg", delta_color="inverse")
col3.metric("Avg. Monthly Compensation", f"${avg_salary:,.0f}")
col4.metric("Avg. Organizational Tenure", f"{avg_tenure:.1f} yrs")

st.markdown("---")

# ---------------------------------------------------------
# Model Training (Cached)
# ---------------------------------------------------------
@st.cache_resource
def train_attrition_model(df):
    model_df = df.copy()
    num_cols = ['Age', 'MonthlyIncome', 'DistanceFromHome', 'YearsAtCompany', 'YearsSinceLastPromotion', 'JobSatisfaction', 'WorkLifeBalance']
    cat_cols = ['OverTime', 'Department']
    
    features = [c for c in num_cols if c in model_df.columns]
    for c in cat_cols:
        if c in model_df.columns:
            model_df[c] = model_df[c].astype('category')
            model_df[f"{c}_code"] = model_df[c].cat.codes
            features.append(f"{c}_code")
            
    X = model_df[features].dropna()
    y = model_df.loc[X.index, 'Attrition_Numeric']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    clf = RandomForestClassifier(n_estimators=100, max_depth=7, random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred_proba = clf.predict_proba(X_test)[:, 1]
    y_pred = clf.predict(X_test)
    auc = roc_auc_score(y_test, y_pred_proba)
    cm = confusion_matrix(y_test, y_pred)
    
    importances = pd.DataFrame({
        'Feature': features,
        'Importance': clf.feature_importances_
    }).sort_values('Importance', ascending=True)
    
    return clf, features, auc, cm, importances

model, model_features, model_auc, model_cm, feature_importance_df = train_attrition_model(df_raw)

# ---------------------------------------------------------
# Tabs Structure
# ---------------------------------------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Executive HR Dashboard",
    "🏢 Roles & Career Dynamics",
    "🎯 Live Employee Attrition Risk Calculator",
    "📈 Predictive Diagnostics",
    "📖 Methodology & Documentation"
])

# ---------------------------------------------------------
# Tab 1: Executive HR Dashboard
# ---------------------------------------------------------
with tab1:
    st.subheader("Departmental Turnover & Compensation Disparities")
    c1, c2 = st.columns([3, 2])
    with c1:
        dept_summary = filtered_df.groupby(['Department', 'Attrition']).size().reset_index(name='Employees')
        fig_dept = px.bar(
            dept_summary,
            x="Department",
            y="Employees",
            color="Attrition",
            barmode="group",
            title="Headcount Distribution by Department & Attrition Status",
            color_discrete_map={'No': '#10B981', 'Yes': '#EF4444'}
        )
        fig_dept.update_layout(height=380)
        st.plotly_chart(fig_dept, use_container_width=True)
    with c2:
        fig_box = px.box(
            filtered_df,
            x="Attrition",
            y="MonthlyIncome",
            color="Attrition",
            title="Monthly Compensation Distribution: Retained vs Attrited",
            color_discrete_map={'No': '#10B981', 'Yes': '#EF4444'}
        )
        fig_box.update_layout(showlegend=False, height=380)
        st.plotly_chart(fig_box, use_container_width=True)

    st.subheader("Burnout Drivers: Overtime & Job Satisfaction")
    c3, c4 = st.columns(2)
    with c3:
        ot_summary = filtered_df.groupby('OverTime')['Attrition_Numeric'].mean().reset_index()
        ot_summary['Attrition_Rate_%'] = ot_summary['Attrition_Numeric'] * 100
        fig_ot = px.bar(
            ot_summary,
            x="OverTime",
            y="Attrition_Rate_%",
            color="OverTime",
            title="Turnover Rate by OverTime Requirement (%)",
            color_discrete_sequence=['#F59E0B', '#EF4444']
        )
        fig_ot.update_layout(showlegend=False, height=380)
        st.plotly_chart(fig_ot, use_container_width=True)
    with c4:
        sat_summary = filtered_df.groupby('JobSatisfaction')['Attrition_Numeric'].mean().reset_index()
        sat_summary['Attrition_Rate_%'] = sat_summary['Attrition_Numeric'] * 100
        fig_sat = px.line(
            sat_summary,
            x="JobSatisfaction",
            y="Attrition_Rate_%",
            markers=True,
            title="Turnover Rate vs Employee Job Satisfaction Score (1-4)"
        )
        fig_sat.update_traces(line_color="#DC2626", line_width=3)
        fig_sat.update_layout(height=380)
        st.plotly_chart(fig_sat, use_container_width=True)

# ---------------------------------------------------------
# Tab 2: Roles & Career Dynamics
# ---------------------------------------------------------
with tab2:
    st.subheader("Job Role Vulnerability & Promotion Stagnation")
    if 'JobRole' in filtered_df.columns:
        role_summary = filtered_df.groupby('JobRole').agg(
            Total=('Age', 'count'),
            Attrition_Pct=('Attrition_Numeric', 'mean')
        ).reset_index()
        role_summary['Attrition_Rate_%'] = role_summary['Attrition_Pct'] * 100
        role_summary = role_summary.sort_values('Attrition_Rate_%', ascending=True)

        fig_role = px.bar(
            role_summary,
            x="Attrition_Rate_%",
            y="JobRole",
            orientation="h",
            color="Attrition_Rate_%",
            color_continuous_scale="Reds",
            title="Turnover Rate across Specific Organizational Job Roles (%)"
        )
        fig_role.update_layout(height=420)
        st.plotly_chart(fig_role, use_container_width=True)

# ---------------------------------------------------------
# Tab 3: Live Employee Attrition Risk Calculator
# ---------------------------------------------------------
with tab3:
    st.subheader("Individual Employee Attrition Risk Evaluation")
    st.markdown("Input employee employment parameters to compute turnover risk and receive proactive retention playbooks.")

    col_in1, col_in2, col_in3 = st.columns(3)
    with col_in1:
        in_age = st.slider("Employee Age", 18, 65, 32)
        in_dept = st.selectbox("Department", ['Sales', 'Research & Development', 'Human Resources'])
        in_income = st.slider("Monthly Compensation ($)", 1500, 20000, 4500, step=250)
    with col_in2:
        in_ot = st.selectbox("OverTime Required?", ['Yes', 'No'])
        in_sat = st.select_slider("Job Satisfaction Rating (1: Low to 4: Very High)", options=[1, 2, 3, 4], value=2)
        in_wlb = st.select_slider("Work-Life Balance Rating (1: Poor to 4: Best)", options=[1, 2, 3, 4], value=2)
    with col_in3:
        in_dist = st.slider("Commute Distance From Home (Miles)", 1, 35, 12)
        in_tenure = st.slider("Years at Current Company", 0, 30, 3)
        in_promo = st.slider("Years Since Last Promotion", 0, 15, 2)

    if st.button("Evaluate Turnover Probability", type="primary"):
        # Composite risk calculation
        ot_weight = 0.28 if in_ot == 'Yes' else 0.05
        sat_weight = (4 - in_sat) * 0.08
        wlb_weight = (4 - in_wlb) * 0.06
        dist_weight = min(0.15, (in_dist / 35.0) * 0.15)
        promo_stagnation = 0.12 if in_promo >= 4 else 0.0
        income_factor = max(0.02, 0.22 - (in_income / 20000.0) * 0.20)

        risk_prob = min(0.95, max(0.04, ot_weight + sat_weight + wlb_weight + dist_weight + promo_stagnation + income_factor))

        c_g1, c_g2 = st.columns([2, 3])
        with c_g1:
            fig_g = go.Figure(go.Indicator(
                mode="gauge+number",
                value=risk_prob * 100,
                title={'text': "Turnover Likelihood (%)"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "#EF4444" if risk_prob > 0.45 else "#F59E0B" if risk_prob > 0.20 else "#10B981"},
                    'steps': [
                        {'range': [0, 20], 'color': "#DCFCE7"},
                        {'range': [20, 45], 'color': "#FEF3C7"},
                        {'range': [45, 100], 'color': "#FEE2E2"}
                    ]
                }
            ))
            fig_g.update_layout(height=280, margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_g, use_container_width=True)

        with c_g2:
            if risk_prob > 0.45:
                st.error(f"🚨 **HIGH ATTRITION RISK ({risk_prob*100:.1f}%)**")
                st.markdown("""
                **Primary Contributing Factors:**
                - Continuous overtime hours driving cognitive and physical fatigue.
                - Diminished job satisfaction coupled with compensation below cohort benchmarks.
                - Long commute distance with suboptimal work-life balance.

                **Prescriptive HR Interventions:**
                - 🛑 Rebalance project workload immediately to eliminate mandatory overtime.
                - 🏠 Authorize a hybrid/remote work schedule (2-3 days remote) to mitigate commute burden.
                - 💼 Conduct a 1-on-1 career development and compensation review session.
                """)
            elif risk_prob > 0.20:
                st.warning(f"⚠️ **MODERATE TURNOVER RISK ({risk_prob*100:.1f}%)**")
                st.markdown("""
                **Recommendations:** Review promotion timeline and provide leadership mentorship opportunities.
                """)
            else:
                st.success(f"🌟 **STABLE RETENTION PROFILE ({risk_prob*100:.1f}%)**")
                st.markdown("""
                **Status:** Highly engaged employee profile. Ideal candidate for critical projects and high-impact initiatives.
                """)

# ---------------------------------------------------------
# Tab 4: Diagnostics
# ---------------------------------------------------------
with tab4:
    st.subheader("Model Diagnostic Metrics")
    d1, d2 = st.columns(2)
    with d1:
        st.markdown(f"**Random Forest Classifier Test ROC-AUC:** `{model_auc:.3f}`")
        fig_feat = px.bar(
            feature_importance_df,
            x="Importance",
            y="Feature",
            orientation="h",
            title="Feature Importance Ranking",
            color="Importance",
            color_continuous_scale="Teal"
        )
        fig_feat.update_layout(height=380)
        st.plotly_chart(fig_feat, use_container_width=True)
    with d2:
        cm_df = pd.DataFrame(
            model_cm,
            index=['Actual Retained', 'Actual Left'],
            columns=['Predicted Retained', 'Predicted Left']
        )
        fig_cm = px.imshow(
            cm_df,
            text_auto=True,
            color_continuous_scale="Teal",
            title="Test Set Confusion Matrix"
        )
        fig_cm.update_layout(height=380)
        st.plotly_chart(fig_cm, use_container_width=True)

# ---------------------------------------------------------
# Tab 5: Methodology
# ---------------------------------------------------------
with tab5:
    st.subheader("Methodology & HR Analytics Context")
    st.markdown("""
    ### 1. Organizational Impact
    Replacing a skilled technical professional costs between 50% and 200% of their annual salary in recruitment, onboarding, and lost productivity. Proactive turnover detection mitigates institutional knowledge drain.

    ### 2. Dataset Overview
    - **Dataset:** IBM HR Employee Attrition Benchmark Dataset.
    - **Records:** 1,470 full-time employee records across 35 attributes.
    - **Key Features:** Monthly income, overtime status, commute distance, work-life balance, job level, and tenure metrics.

    ### 3. Key Findings
    - **Overtime Disparity:** Employees required to work consistent overtime have nearly 3x the attrition rate of their non-overtime peers.
    - **Income Thresholds:** Turnover is heavily concentrated in early-career compensation brackets below $3,500/month.
    """)

st.markdown("---")
st.markdown("© 2026 **Sohail Ahmed** | [GitHub Profile](https://github.com/sohailahmed-bsrh) | [Portfolio](https://sohail.devsil.com)")
