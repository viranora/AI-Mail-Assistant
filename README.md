# 📧 AI Mail Assistant (Hybrid Logic)

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red.svg)
![Scikit-Learn](https://img.shields.io/badge/Library-Scikit--Learn-orange.svg)
![Status](https://img.shields.io/badge/Status-Live%20Demo-green.svg)

A smart email prioritization tool that uses a **Hybrid AI Approach** combining Machine Learning (NLP) with Rule-Based Engineering logic to categorize emails and calculate an "Urgency Score" (0-100).

## 🚀 Live Demo
Try the application live here:  
👉 **[AI Mail Assistant Live Dashboard](https://ai-mail-assistant-fmajvkyzitsqk49uupxy2z.streamlit.app/)**

---

## 💡 Project Overview
In a world of information overload, a simple spam filter is not enough. This project aims to answer two questions for every incoming email:
1. **What is it?** (Category: Work, Personal, Finance, Spam)
2. **How urgent is it?** (Urgency Score: 0-100)

Unlike standard black-box AI models, this system is **transparent and explainable**. It tells you exactly *why* an email was marked as urgent (e.g., "VIP Sender", "Panic Keywords", "Time Sensitivity").

## 🛠️ Technical Architecture

This project utilizes a **Hybrid Architecture** to overcome the limitations of pure ML models:

### 1. The Classifier (Machine Learning)
* **Algorithm:** Multinomial Naive Bayes (Scikit-learn).
* **Vectorization:** TF-IDF (Term Frequency-Inverse Document Frequency).
* **Function:** Classifies the email content into categories (`Work`, `Personal`, `Spam`, `Finance`) based on a custom dataset.

### 2. The Logic Engine (Rule-Based Heuristics)
* **Regex Pattern Matching:** Scans for high-pressure keywords (e.g., "ASAP", "Deadline", "Critical").
* **Metadata Analysis:** Checks for "Caps Lock" in subjects and identifies specific time patterns (e.g., "2 hours", "Tomorrow").
* **VIP System:** A predefined list of important senders that significantly boosts the urgency score.

### 3. The Safety Layer (Engineering Logic)
* **Override Mechanism:** Prevents critical errors (False Positives). For example, if a "VIP Sender" (like Mom or Boss) sends an email that the ML model predicts as "Spam", the system overrides the ML decision to ensure the message is seen.

---

## 📸 Screenshots

| Input Form | AI Analysis & Reasoning |
|:---:|:---:|
| User inputs sender, subject, and body. | System outputs Urgency Score, Category, and Actionable Insights. |

*(Screenshots of the Streamlit dashboard can be added here)*

---

## 📦 Tech Stack

* **Language:** Python 3.x
* **Frontend:** Streamlit (Web Interface)
* **ML & Data:** Scikit-learn, Pandas, Numpy
* **Text Processing:** Re (Regular Expressions)

---

## 📂 Project Structure

```text
AI-Mail-Assistant/
├── app.py              # Streamlit Frontend Application
├── assistant.py        # Core Logic (ML Class & Rules)
├── dataset.csv         # Training Data for the Model
├── main.py             # CLI version for testing
├── requirements.txt    # Project dependencies
└── README.md           # Documentation

by sema
