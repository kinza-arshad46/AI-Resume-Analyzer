import streamlit as st
from utils import extract_text
from analyzer import analyze_resume 
import warnings
warnings.filterwarnings("ignore")


st.set_page_config(page_title = "AI Resume Analyzer", layout = "wide")
st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume File", type = ["pdf"])

if uploaded_file:
    text = extract_text(uploaded_file)
    found_skills, missing_skills, score = analyze_resume(text)

    st.subheader("Resume Score")
    st.progress(score)
    st.write(f"score: {score}/100")

    st.subheader("Found Skills")
    st.write(found_skills)

    st.subheader("Missing Skills")
    st.write(missing_skills)

    st.subheader("Suggestion")
    if score < 50:
        st.warning("Add more Technical Skills and Project")
    else:
        st.success("Good Resume!")

   
