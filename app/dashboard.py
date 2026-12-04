import streamlit as st
import pandas as pd

# Dashboard title
st.title("AI Impact on Jobs")

st.write("Analysis of AI and job automation exposure")

# Sample job data
data = {
    "Job Role": [
        "Data Entry Operator",
        "Customer Support",
        "Software Developer",
        "Graphic Designer",
        "Teacher"
    ],
    "AI Exposure": [90, 75, 50, 60, 25]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display job data
st.subheader("Job Roles and AI Exposure")
st.dataframe(df)

# Calculate average
average = df["AI Exposure"].mean()

st.metric("Average AI Exposure", f"{average}%")

# Display chart
st.subheader("AI Exposure Comparison")
st.bar_chart(df.set_index("Job Role"))

st.caption("Note: All percentages are illustrative sample values.")

# AI Exposure Classification

def classify_exposure(score):
    if score >= 70:
        return "High"
    elif score >= 40:
        return "Medium"
    else:
        return "Low"

df["AI Risk Level"] = df["AI Exposure"].apply(classify_exposure)

st.subheader("AI Exposure Risk Classification")
st.dataframe(df)

st.subheader("Key Insights")

st.write("1. Data Entry Operator has the highest AI exposure.")

st.write("2. Customer Support also has high AI exposure.")

st.write("3. Teacher has the lowest AI exposure.")

st.write("4. Average AI exposure across all jobs is 60%.")

# Conclusion
st.subheader("Conclusion")

st.write(
    "AI and automation may significantly impact some job roles. "
    "People should improve their digital skills and learn new technologies "
    "to adapt to future job market changes."
)
