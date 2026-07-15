# AI-Driven-Emotion-Detection
The AI-Driven Emotion Detection &amp; Personalized Learning Support Platform is an end-to-end system that transforms a learner’s free-text description of their study challenge into an emotion-aware, supportive response
# 🎓 AI-Driven Emotion Detection & Personalized Learning Support Platform

> An AI-powered educational support system that detects student emotions from text and generates personalized learning guidance using Deep Learning and Generative AI.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange)
![BERT](https://img.shields.io/badge/BERT-NLP-green)
![Gemini](https://img.shields.io/badge/Google-Gemini-blue)

---

## 📖 Overview

The **AI-Driven Emotion Detection & Personalized Learning Support Platform** is an intelligent educational assistant designed to improve the learning experience by understanding students' emotional states.

Students describe their academic challenges in natural language, and the system automatically detects emotions such as:

- 😊 Confident
- 🤔 Curious
- 😕 Confused
- 😣 Frustrated
- 😴 Bored

After emotion detection, **Google Gemini AI** generates personalized learning guidance, motivational messages, and study recommendations.

The platform also includes an analytics dashboard for educators to monitor emotion trends and student interactions.

---

## ✨ Features

- 🎯 Emotion Detection from student text
- 🤖 Google Gemini AI integration
- 🧠 BERT & BiLSTM emotion classification
- 📊 Interactive analytics dashboard
- 📈 Emotion trend visualization
- 💬 Personalized AI-generated study guidance
- 📂 CSV interaction history
- 🌙 Modern responsive UI
- 📱 Streamlit web application

---

## 🏗️ System Architecture

```text
Student Input
      │
      ▼
Text Preprocessing
      │
      ▼
Rule-Based Keyword Detection
      │
      ▼
Emotion Detection
(BiLSTM + BERT)
      │
      ▼
Mixed Emotion Analysis
      │
      ▼
Google Gemini AI
      │
      ▼
Personalized Learning Support
      │
      ▼
Analytics Dashboard
      │
      ▼
CSV History Storage
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | Web Interface |
| TensorFlow / Keras | BiLSTM Model |
| Hugging Face Transformers | BERT Model |
| Google Gemini API | Generative AI Responses |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Plotly | Interactive Charts |
| Matplotlib | Data Visualization |
| Scikit-learn | Machine Learning Utilities |

---

## 📂 Project Structure

```text
AI-Driven-Emotion-Detection/
│
├── app.py
├── emotion_model.py
├── preprocessing.py
├── keywords.py
├── gemini_helper.py
├── dashboard.py
├── style.css
├── requirements.txt
│
├── dataset/
│   └── emotions.csv
│
├── models/
│   ├── bert_model/
│   └── bilstm_model.h5
│
├── history/
│   └── interactions.csv
│
├── assets/
│   ├── logo.png
│   └── banner.png
│
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Driven-Emotion-Detection.git

cd AI-Driven-Emotion-Detection
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Gemini API

Create a `.env` file in the project root.

```text
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

Get your API key from:

https://aistudio.google.com/

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your default browser.

---

## 🖥️ Example Usage

### Input

```text
I don't understand recursion and I feel frustrated.
```

### Detected Emotions

```text
Confused      82%

Frustrated    14%

Curious        4%
```

### AI Response

```text
Don't worry! Recursion is one of the most challenging topics for beginners.

Try these steps:

• Understand the base case.
• Learn recursive thinking with simple examples.
• Practice factorial and Fibonacci problems.
• Solve one problem at a time.

Keep learning—you are making progress!
```

---

## 📊 Dashboard

The dashboard provides:

- Emotion Distribution
- Student Emotion Trends
- Model Performance
- Total Analyses
- Daily Activity
- Interaction History

---

## 🎯 Use Cases

### 👨‍🏫 Educators & Teaching Assistants

- Detect student emotions automatically
- Prioritize struggling learners
- Generate empathetic AI responses
- Monitor emotion trends
- Improve student engagement

---

### 👨‍🎓 Self-Learning Students

- Receive instant personalized support
- Understand emotional learning patterns
- Get AI-generated study recommendations
- Track learning progress

---

## 🚀 Future Enhancements

- 🎤 Voice Emotion Detection
- 😊 Facial Emotion Recognition
- 🌐 Multilingual Support
- 📱 Mobile Application
- ☁ Cloud Deployment
- 📚 LMS Integration
- 🎯 Personalized Study Planner
- 📄 PDF Report Generation
- 📧 Email Notifications
- 🧩 AI Quiz Generation

---

## 📈 Advantages

- Faster academic support
- Personalized learning experience
- Emotion-aware assistance
- Improved learner engagement
- Reduced educator workload
- Real-time AI guidance
- Data-driven educational insights

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

K.Venkata Sameer Reddy

B.Tech Final Year Student

AI | Machine Learning | Deep Learning | Generative AI

---

## ⭐ If you found this project useful, don't forget to Star the repository!
# My Portfolio

## Live Demo
🔗 https://your-demo-url.com

## Features
- Responsive design
- Dark mode
- 7794002449
