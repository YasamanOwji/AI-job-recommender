import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from src.recommender import recommend_jobs

st.set_page_config(page_title="AI Job Recommender", layout="centered")

st.title("AI Job Recommender")
st.markdown("Find the best job based on your skills")

st.markdown("---")

user_input = st.text_input(
    "Enter your skills",
    placeholder="python sql machine-learning"
)

if st.button("Find Jobs"):

    if user_input.strip() == "":
        st.warning("Please enter your skills")
    else:
        data = pd.read_csv("data/jobs.csv")

        results = recommend_jobs(user_input, data)

        st.success("Top Job Matches")

        # result
        for i, row in results.iterrows():
            st.markdown(f"### {row['job']}")
            st.write(f"Similarity Score: {round(row['score'], 2)}")
            st.write(f"Required Skills: {row['skills']}")
            st.markdown("---")

        # visualization
        st.subheader("Similarity Visualization")

        fig, ax = plt.subplots()

        ax.barh(results["job"], results["score"])
        ax.set_xlabel("Score")
        ax.set_ylabel("Jobs")

        st.pyplot(fig)

        # career path
        st.subheader("Career Path Suggestion")

        top_job = results.iloc[0]

        user_skills = set(user_input.split())
        job_skills = set(top_job["skills"].split())

        missing = job_skills - user_skills

        if missing:
            st.write(f"To become a {top_job['job']}, learn:")
            for skill in missing:
                st.write("-", skill)
        else:
            st.success("You are already a strong match!")
