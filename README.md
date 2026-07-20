# AI Job Recommender System

An intelligent job recommendation system that suggests relevant career paths based on user skills using Natural Language Processing techniques.

## Author
YasamanOwji

---

## Overview

This project implements a real-world recommendation engine using TF-IDF vectorization and cosine similarity.

It matches user skills with job requirements and provides:

- Job recommendations
- Similarity scores
- Missing skills (career path guidance)

---

## Features

- NLP-based job matching (TF-IDF)
- Cosine similarity ranking
- Interactive UI with Streamlit
- Similarity visualization (charts)
- Career path suggestions

---

## Tech Stack

- Python
- Pandas
- Scikit-learn
- Streamlit
- Matplotlib

---

## How It Works

1. User enters skills
2. Skills and job descriptions are vectorized
3. Cosine similarity is calculated
4. Top jobs are ranked
5. Missing skills are identified

---

## Project Structure

ai-job-recommender/
├── app.py
├── data/
│   └── jobs.csv
├── src/
│   └── recommender.py
├── requirements.txt
└── README.md

---

## Future Improvements

- Real-world job dataset integration
- Deep learning-based recommendation
- API deployment with FastAPI
- User profile tracking

---

## License

MIT
