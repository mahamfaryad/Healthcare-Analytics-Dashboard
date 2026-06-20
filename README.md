# 🩺 Healthcare Analytics & Diagnostic Tracker

A clinical analytics dashboard built using **Python** and **Streamlit** to track patient diagnostic insights and hospital operational efficiency.

## 🚀 Features

* **Diagnostic Insights:** Explore biomarker score distributions across different diagnostic categories (Pancreatic Metrics, Neurodegenerative Indicators, General Health).
* **Interactive Scatter Analysis:** Visualize Biomarker Score vs Age, color-coded by Admission Type and sized by Stay Duration.
* **Operational Efficiency Tracking:** Compare average hospital stay duration across admission types (Emergency, Urgent, Elective).
* **Raw Data Explorer:** Expandable view of the full cleaned patient clinical dataset.
* **Tabbed Interface:** Clean separation between diagnostic insights and operational efficiency views.

## 🛠️ Tech Stack

* **Language:** Python
* **Framework:** Streamlit
* **Libraries:** Pandas, NumPy, Plotly Express

## 💻 How to Run Locally

1. Clone this repository or download `app.py`.
2. Open your terminal and install dependencies:

   ```bash
   pip install streamlit pandas numpy plotly
   ```

3. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```

4. Your default browser will open automatically at `http://localhost:8501` displaying the dashboard.

## 📊 Data

The app uses a synthetic Electronic Health Record (EHR) dataset generated on the fly, containing:

* **Patient_ID** – Unique patient identifier
* **Age** – Patient age (18–85)
* **Diagnostic_Category** – Pancreatic Metrics, Neurodegenerative Indicators, or General Health
* **Biomarker_Score** – Normalized biomarker value (0.1–1.0)
* **Stay_Duration_Days** – Length of hospital stay (1–15 days)
* **Admission_Type** – Emergency, Urgent, or Elective

> ⚠️ Note: This is synthetic/sample data for demonstration purposes only and does not represent real patient records.

## 📈 Usage

1. Open the **Diagnostic Insights** tab and select a diagnosis domain from the dropdown.
2. View the scatter plot of Biomarker Score vs Age, color-coded by Admission Type.
3. Switch to the **Operational Efficiency** tab to see average length of stay by admission urgency.
4. Expand "View Cleaned Patient Clinical Dataset" to inspect the full underlying data table.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to open a pull request or file an issue.

## 📄 License

This project is open-source and available under the MIT License.
