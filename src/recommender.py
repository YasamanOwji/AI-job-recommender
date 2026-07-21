from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_jobs(user_input, jobs_data):
    job_skills = jobs_data["skills"].tolist()

    all_text = job_skills + [user_input]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(all_text)

    similarity = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    scores = similarity.flatten()

    jobs_data["score"] = scores

    results = jobs_data.sort_values(by="score", ascending=False)

    return results.head(5)
