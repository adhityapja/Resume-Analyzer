import fitz
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------
# Extract text from PDF
# -----------------------------
def extract_text_from_pdf(uploaded_file):
    text = ""
    with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text


# -----------------------------
# Clean text
# -----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text


# -----------------------------
# Calculate similarity (Improved TF-IDF)
# -----------------------------
def calculate_similarity(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        sublinear_tf=True
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(float(similarity[0][0]) * 100, 2)


# -----------------------------
# Extract Top JD Keywords Dynamically
# -----------------------------
def extract_top_jd_keywords(job_description, top_n=10):

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([job_description])

    scores = zip(
        vectorizer.get_feature_names_out(),
        tfidf_matrix.toarray()[0]
    )

    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)

    return [word for word, score in sorted_scores[:top_n]]


# -----------------------------
# Extract skills from text
# -----------------------------
def extract_skills(text, skill_list):
    found_skills = []
    for skill in skill_list:
        if skill in text:
            found_skills.append(skill)
    return found_skills


# -----------------------------
# ATS Optimization Check
# -----------------------------
def ats_analysis(resume_text):

    suggestions = []

    word_count = len(resume_text.split())

    if word_count < 250:
        suggestions.append("Resume is too short. Add detailed project descriptions.")

    if "%" not in resume_text and "increase" not in resume_text and "improved" not in resume_text:
        suggestions.append("Add measurable achievements (e.g., improved accuracy by 15%).")

    if "project" not in resume_text:
        suggestions.append("Include a clearly defined Projects section.")

    if "experience" not in resume_text:
        suggestions.append("Add internship or practical experience section.")

    return suggestions


# -----------------------------
# Get Top Resume Keywords
# -----------------------------
def get_top_keywords(text):

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([text])

    scores = zip(
        vectorizer.get_feature_names_out(),
        tfidf_matrix.toarray()[0]
    )

    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)

    return sorted_scores[:10]