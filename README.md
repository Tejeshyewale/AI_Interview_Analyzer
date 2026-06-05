# 🎤 AI Interview Analyzer

> An AI-powered mock interview platform that evaluates candidate responses using Machine Learning, Resume Analysis, Voice Interaction, and Real-time Performance Analytics.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-WebApp-red)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green)
![SQLite](https://img.shields.io/badge/SQLite-Database-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🚀 Overview

AI Interview Analyzer is an intelligent interview preparation platform designed to simulate real interview experiences. Users can upload their resumes, receive AI-generated interview questions, answer via text or voice, and receive instant feedback with performance analytics.

The platform combines Natural Language Processing (NLP), Resume Parsing, Sentiment Analysis, Voice Technology, and Facial Presence Detection to create a comprehensive interview evaluation experience.

---

## ✨ Features

### 📄 Resume-Based Question Generation

* Upload PDF or TXT resumes.
* Extract key skills and information.
* Generate personalized interview questions.

### 🎙️ Voice & Text Responses

* Answer questions using:

  * Text Input
  * Voice Input (Speech Recognition)

### 🤖 AI-Powered Evaluation

* Analyze candidate responses.
* Generate performance scores.
* Provide instant feedback.

### 📷 Face Detection Bonus

* Detect candidate presence using webcam.
* Reward active participation.

### 📊 Interactive Analytics Dashboard

* Visualize interview performance.
* Track score history.
* Monitor progress over multiple sessions.

### 🔐 Secure Authentication

* User Signup/Login system.
* JWT-based authentication.
* Secure session management.

---

## 🏗️ System Architecture

```text
User
 │
 ▼
Resume Upload
 │
 ▼
Resume Parser
 │
 ▼
Question Generator
 │
 ▼
Interview Session
 │
 ├── Text Answer
 │
 ├── Voice Answer
 │
 └── Face Detection
 │
 ▼
ML Evaluation Engine
 │
 ▼
Score Generation
 │
 ▼
Analytics Dashboard
```

---

## 🛠️ Tech Stack

| Category         | Technologies        |
| ---------------- | ------------------- |
| Frontend         | Streamlit           |
| Backend          | Python              |
| Database         | SQLite              |
| Authentication   | JWT                 |
| Machine Learning | Scikit-Learn        |
| Data Processing  | Pandas, NumPy       |
| Visualization    | Plotly              |
| Voice Processing | Web Speech API      |
| Face Detection   | OpenCV              |
| Resume Parsing   | PDF/Text Extraction |

---

## 📂 Project Structure

```bash
AI_Interview_Analyzer/
│
├── app.py
├── auth.py
├── database.py
├── database.db
│
├── model.pkl
├── vectorizer.pkl
│
├── utils/
│   ├── resume_parser.py
│   ├── question_generator.py
│   └── face_detection.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Tejeshyewale/AI_Interview_Analyze.git
cd AI_Interview_Analyze
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

---

## 🎯 Workflow

### Step 1

Create an account or log in.

### Step 2

Upload your resume.

### Step 3

Generate personalized interview questions.

### Step 4

Answer using text or voice.

### Step 5

Get evaluated by the AI system.

### Step 6

View detailed analytics and performance reports.

---

## 📈 Future Enhancements

* LLM-Based Answer Evaluation
* Adaptive Interview Difficulty
* Industry-Specific Interview Modes
* Emotion & Confidence Analysis
* AWS Cloud Deployment
* Real-Time Interview Reports
* Multi-Language Support

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Add new feature"
```

4. Push changes

```bash
git push origin feature-name
```

5. Create a Pull Request

---

## 👨‍💻 Author

**Tejesh Yewale**

Computer Engineering Student | Data Science Enthusiast | AWS Learner

* GitHub: https://github.com/Tejeshyewale
* LinkedIn: Add Your LinkedIn Profile

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Your support motivates further development and improvements!
