import streamlit as st
from predict import predict_heart_disease
from predict import model_info

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

# -------------------------------------------------
# Custom CSS
# -------------------------------------------------

st.markdown("""
<style>

.main{
    padding-top:20px;
}

h1{
    color:#E63946;
    text-align:center;
}

.result{
    font-size:24px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Title
# -------------------------------------------------

st.title("❤️ Heart Disease Prediction System")

st.write(
    """
    This application predicts whether a patient is likely to have
    heart disease using a Machine Learning model trained on the
    Heart Disease dataset.
    """
)
# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.header("📊 Model Information")

st.sidebar.write(f"**Model:** {model_info['model_name']}")

st.sidebar.write(
    f"**Accuracy:** {model_info['accuracy']:.2%}"
)

st.sidebar.markdown("---")

st.sidebar.info(
    "This prediction is generated using a Logistic Regression model."
)
# -------------------------------------------------
# Patient Information
# -------------------------------------------------

st.markdown("---")
st.header("🩺 Patient Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1, max_value=120, value=45)

    sex = st.selectbox(
        "Sex",
        options=[0, 1],
        format_func=lambda x: "Female" if x == 0 else "Male"
    )

    cp = st.selectbox(
        "Chest Pain Type",
        options=[0, 1, 2, 3],
        format_func=lambda x: [
            "Typical Angina",
            "Atypical Angina",
            "Non-anginal Pain",
            "Asymptomatic"
        ][x]
    )

    trestbps = st.number_input(
        "Resting Blood Pressure (mm Hg)",
        min_value=80,
        max_value=250,
        value=120
    )

    chol = st.number_input(
        "Serum Cholesterol (mg/dl)",
        min_value=100,
        max_value=700,
        value=200
    )

    fbs = st.selectbox(
        "Fasting Blood Sugar > 120 mg/dl",
        options=[0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

with col2:

    restecg = st.selectbox(
        "Resting ECG",
        options=[0, 1, 2]
    )

    thalach = st.number_input(
        "Maximum Heart Rate",
        min_value=50,
        max_value=250,
        value=150
    )

    exang = st.selectbox(
        "Exercise Induced Angina",
        options=[0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

    oldpeak = st.number_input(
        "ST Depression",
        min_value=0.0,
        max_value=10.0,
        value=1.0,
        step=0.1
    )

    slope = st.selectbox(
        "Slope",
        options=[0, 1, 2]
    )

    ca = st.selectbox(
        "Number of Major Vessels",
        options=[0, 1, 2, 3, 4]
    )

    thal = st.selectbox(
        "Thalassemia",
        options=[0, 1, 2, 3]
    )
    # -------------------------------------------------
# Prediction Button
# -------------------------------------------------

st.markdown("---")

if st.button("🔍 Predict Heart Disease", use_container_width=True):

    user_data = {
        "age": age,
        "sex": sex,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }

    prediction, confidence, probability = predict_heart_disease(user_data)
    st.markdown("---")

    st.subheader("📊 Prediction Result")

    if prediction == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk of Heart Disease")

    st.metric(
        label="Prediction Confidence",
        value=f"{confidence:.2%}"
    )
    st.subheader("Prediction Probability")

    st.write(
        f"🟢 No Heart Disease: **{probability[0]:.2%}**"
    )
    st.progress(float(probability[0]))

    st.write(
        f"🔴 Heart Disease: **{probability[1]:.2%}**"
    )
    with st.expander("📋 Patient Information Entered"):

     st.json(user_data)
   