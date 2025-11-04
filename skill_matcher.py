from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_skills(resume_text, job_desc):
    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform([resume_text, job_desc])
    score = round(cosine_similarity(vectors[0:1], vectors[1:2])[0][0] * 100, 2)

    resume_words = set(resume_text.split())
    job_words = set(job_desc.split())
    matched = list(resume_words & job_words)
    missing = list(job_words - resume_words)
    return score, matched[:10], missing[:10]
