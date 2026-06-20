import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Page Configuration
st.set_page_config(page_title="Clinical Analytics Platform", layout="wide")

st.title("🩺 Healthcare Analytics & Diagnostic Tracker")
st.markdown("Clinical operational efficiency tracker and patient diagnostic insights.")

# 2. Synthetic EHR Data Generator
@st.cache_data
def load_healthcare_data():
    np.random.seed(42)
    categories = ['Pancreatic Metrics', 'Neurodegenerative Indicators', 'General Health']
    data = {
        'Patient_ID': [f"PT-{i:04d}" for i in range(1001, 1201)],
        'Age': np.random.randint(18, 85, size=200),
        'Diagnostic_Category': np.random.choice(categories, size=200, p=[0.3, 0.4, 0.3]),
        'Biomarker_Score': np.random.uniform(0.1, 1.0, size=200).round(2),
        'Stay_Duration_Days': np.random.randint(1, 15, size=200),
        'Admission_Type': np.random.choice(['Emergency', 'Urgent', 'Elective'], size=200)
    }
    return pd.DataFrame(data)

df_health = load_healthcare_data()

# 3. Multi-Tab Result Panel
tab1, tab2 = st.tabs(["📊 Diagnostic Insights", "📈 Operational Efficiency"])

with tab1:
    st.subheader("Patient Biomarker Distribution Analysis")
    
    # Filter dropdown
    selected_cat = st.selectbox("Select Diagnosis Domain", df_health['Diagnostic_Category'].unique())
    filtered_df = df_health[df_health['Diagnostic_Category'] == selected_cat]
    
    # Advanced Scatter Plot
    fig_scatter = px.scatter(
        filtered_df, x='Age', y='Biomarker_Score', 
        color='Admission_Type', size='Stay_Duration_Days',
        title=f"Biomarker Scores vs Age for {selected_cat}",
        color_discrete_sequence=px.colors.qualitative.Vivid
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

with tab2:
    st.subheader("Hospital Stay Duration Factors")
    
    # Data aggregation for hospital metrics
    avg_stay = df_health.groupby('Admission_Type')['Stay_Duration_Days'].mean().reset_index()
    
    # Bar Chart for operation efficiency
    fig_bar = px.bar(
        avg_stay, x='Admission_Type', y='Stay_Duration_Days',
        text_auto='.2f', title="Average Length of Stay by Admission Urgency",
        color='Admission_Type', color_discrete_sequence=px.colors.qualitative.Dark2
    )
    st.plotly_chart(fig_bar, use_container_width=True)
    
    # Expandable raw data view
    with st.expander("View Cleaned Patient Clinical Dataset"):
        st.dataframe(df_health, use_container_width=True)