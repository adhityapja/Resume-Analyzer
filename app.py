import streamlit as st
from utils import (
    extract_text_from_pdf,
    clean_text,
    calculate_similarity,
    extract_top_jd_keywords,
    extract_skills,
    ats_analysis,
    get_top_keywords
)

st.set_page_config(page_title="AI Resume Intelligence", layout="centered")

# -----------------------------
# Custom CSS Styling
# -----------------------------
st.markdown("""
<style>

.main {
    background: linear-gradient(to right, #141E30, #243B55);
    color: white;
}

h1, h2, h3 {
    color: #00F5A0;
}

.stButton>button {
    background-color: #00F5A0;
    color: black;
    border-radius: 10px;
    font-weight: bold;
}

.stTextArea textarea {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.markdown("""
<h1 style='text-align: center;'>🚀 AI Resume Intelligence System</h1>
<p style='text-align: center;'>Dynamic NLP-Based Internship Readiness Evaluation</p>
""", unsafe_allow_html=True)

# -----------------------------
# Inputs
# -----------------------------
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description Here")

# -----------------------------
# Analyze Button
# -----------------------------
if st.button("Analyze Resume"):

    if uploaded_file is not None and job_description != "":

        resume_text_raw = extract_text_from_pdf(uploaded_file)

        resume_text = clean_text(resume_text_raw)
        job_description_clean = clean_text(job_description)

        # Similarity Score
        similarity_score = calculate_similarity(resume_text, job_description_clean)

        # Extract dynamic JD keywords
        jd_keywords = extract_top_jd_keywords(job_description_clean)

        # Match skills dynamically
        resume_skills = extract_skills(resume_text, jd_keywords)
        missing_skills = list(set(jd_keywords) - set(resume_skills))

        # -----------------------------
        # Score Section
        # -----------------------------
        st.markdown("## 📊 Resume Match Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Match Score", f"{similarity_score}%")

        with col2:
            if similarity_score >= 75:
                st.success("Strong Profile")
            elif similarity_score >= 50:
                st.warning("Moderate Match")
            else:
                st.error("Low Match")

        st.progress(int(similarity_score))

        # -----------------------------
        # JD Keywords
        # -----------------------------
        st.markdown("## 🎯 Key Requirements from Job Description")
        for keyword in jd_keywords:
            st.markdown(f"- {keyword}")

        # -----------------------------
        # Skill Gap Section
        # -----------------------------
        st.markdown("## 🧠 Skill Gap Analysis")

        st.markdown("### ✅ Matching Areas")
        if resume_skills:
            for skill in resume_skills:
                st.markdown(f"- 🟢 {skill}")
        else:
            st.write("No strong matches detected.")

        st.markdown("### ❌ Missing Areas")
        if missing_skills:
            for skill in missing_skills:
                st.markdown(f"- 🔴 {skill}")
        else:
            st.success("No major skill gaps detected.")

        # -----------------------------
        # Improvement Suggestions
        # -----------------------------
        st.markdown("## 💡 AI Improvement Suggestions")

        if missing_skills:
            for skill in missing_skills:
                st.markdown(f"- Consider adding projects or certifications related to **{skill}**.")
        else:
            st.success("Your resume aligns well with this job description.")

        # -----------------------------
        # ATS Optimization Check
        # -----------------------------
        st.markdown("## 🧠 ATS Optimization Check")

        ats_feedback = ats_analysis(resume_text)

        if ats_feedback:
            for item in ats_feedback:
                st.markdown(f"- ⚠ {item}")
        else:
            st.success("Your resume appears ATS optimized.")

        # -----------------------------
        # Resume Keyword Strength
        # -----------------------------
        st.markdown("## 🔎 Resume Keyword Strength")

        top_keywords = get_top_keywords(resume_text)

        for word, score in top_keywords:
            st.markdown(f"- {word}")

    else:
        st.error("Please upload resume and paste job description.")