import streamlit as st
from symptom_checker import SymptomChecker
from visualizations import create_charts
from report_generator import generate_report

st.set_page_config(page_title="AI Health Symptom Checker", page_icon="🩺")

st.title("🩺 AI Health Symptom Checker")
st.write("Enter symptoms to predict possible health condition.")

checker = SymptomChecker("dataset.csv")
checker.load_data()
checker.train_model()

menu = st.sidebar.radio("Menu", ["Home", "Predict", "Visualizations", "Dataset"])

if menu == "Home":
    st.header("Welcome")
    st.write("""
    This project accepts user symptoms, predicts possible disease,
    generates visual charts, and creates a health report.
    """)

elif menu == "Predict":
    st.header("Disease Prediction")

    symptoms = st.text_area("Enter symptoms", placeholder="Example: fever, cough, headache")

    if st.button("Analyze"):
        if symptoms.strip() == "":
            st.error("Please enter symptoms")
        else:
            disease, confidence, precautions = checker.predict(symptoms)

            st.success(f"Possible Disease: {disease}")
            st.info(f"Confidence Score: {confidence}%")

            st.subheader("Precautions")
            for p in precautions:
                st.write("✅", p)

            report = generate_report(symptoms, disease, confidence, precautions)

            st.subheader("Health Report")
            st.text(report)

            st.download_button(
                "Download Report",
                report,
                file_name="health_report.txt"
            )

elif menu == "Visualizations":
    st.header("Data Visualizations")
    charts = create_charts("dataset.csv")

    for chart in charts:
        st.image(chart)

elif menu == "Dataset":
    st.header("Dataset")
    st.dataframe(checker.data)