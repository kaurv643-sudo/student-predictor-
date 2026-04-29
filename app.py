import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Dummy model
def predict_performance(features):
    return [sum(features)/len(features)]

# Page config
st.set_page_config(page_title="Student Performance Predictor", layout="centered")

# Title
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🎓 Student Performance Predictor</h1>", unsafe_allow_html=True)
st.write("### Enter Student Details")

# Student Info
col1, col2 = st.columns(2)

with col1:
    name = st.text_input("👤 Student Name")

with col2:
    student_class = st.text_input("🏫 Class")

st.write("---")

# 🎯 Number Inputs (NO SLIDER)

study_hours = st.number_input("📚 Study Hours (0-10)", min_value=0, max_value=10, step=1)
attendance = st.number_input("📊 Attendance (%) (0-100)", min_value=0, max_value=100, step=1)
previous = st.number_input("📈 Previous Grades (0-100)", min_value=0, max_value=100, step=1)
assignments = st.number_input("📝 Assignments Score (0-100)", min_value=0, max_value=100, step=1)
midterm = st.number_input("📄 Midterm Marks (0-100)", min_value=0, max_value=100, step=1)

st.write("---")

# Prediction
if st.button("🚀 Predict Performance"):

    if name == "" or student_class == "":
        st.warning("⚠️ Please enter Student Name and Class")
    else:
        with st.spinner("Predicting..."):
            result = predict_performance([study_hours, attendance, previous, assignments, midterm])

        st.markdown("## 📊 Prediction Result")

        # Output Card
        st.markdown(f"""
        <div style="
            background-color:#f0f2f6;
            padding:20px;
            border-radius:10px;
        ">
            <h3>👤 Name: {name}</h3>
            <h4>🏫 Class: {student_class}</h4>
            <h2 style="color:#4CAF50;">📈 Predicted Marks: {result[0]:.2f}</h2>
        </div>
        """, unsafe_allow_html=True)

        # Graph Data
        data = pd.DataFrame({
            "Factors": ["Study Hours", "Attendance", "Previous", "Assignments", "Midterm"],
            "Values": [study_hours, attendance, previous, assignments, midterm]
        })

        st.markdown("### 📊 Performance Graph")
        st.bar_chart(data.set_index("Factors"))

        # Pie Chart
        fig, ax = plt.subplots()
        ax.pie(data["Values"], labels=data["Factors"], autopct='%1.1f%%')
        st.pyplot(fig)

        # Message
        if result[0] >= 75:
            st.success("🌟 Excellent Performance")
        elif result[0] >= 50:
            st.warning("👍 Average Performance")
        else:
            st.error("⚠️ Needs Improvement")

        # Progress
        st.progress(int(result[0]))

st.markdown("---")
st.info("💡 Tip: Regular study and good attendance improve performance!")