# 🛒 Offline Customer Support Chatbot

## 📌 Project Overview
This project implements an offline customer support chatbot for a fictional e-commerce store.  
It demonstrates prompt engineering techniques such as zero-shot and one-shot prompting.

The chatbot processes customer queries and generates responses, which are then evaluated based on quality metrics.

---

## 🎯 Objectives
- Build a chatbot system architecture
- Understand prompt engineering (zero-shot vs one-shot)
- Evaluate AI-generated responses
- Simulate an offline AI system for data privacy

---

## ⚙️ Features
- Zero-shot prompting
- One-shot prompting
- 20 customer queries
- Response evaluation (Relevance, Coherence, Helpfulness)
- Results stored in markdown format

---

## 🧠 Technologies Used
- Python
- Prompt Engineering
- Ollama (conceptual use)
- Markdown for evaluation logs

---

## 📂 Project Structure
offline-chatbot/
│
├── chatbot.py
├── README.md
├── setup.md
├── report.md
│
├── prompts/
│ ├── zero_shot_template.txt
│ └── one_shot_template.txt
│
├── eval/
│ └── results.md

---

## 🚀 How to Run

1. Open terminal
2. Navigate to project folder:
cd offline-chatbot

3. Run the script:

python chatbot.py

4. Open results:

eval/results.md


---

## 📊 Evaluation Metrics
Responses are evaluated using:

- **Relevance** – Does the answer match the query?
- **Coherence** – Is the answer clear and readable?
- **Helpfulness** – Is the answer useful?

---

## 🔍 Zero-shot vs One-shot

- **Zero-shot**: No example provided → less accurate  
- **One-shot**: One example provided → better responses  

👉 Result: One-shot prompting performed better.

---

## ⚠️ Limitations
Due to hardware limitations (low RAM), the Llama 3.2 model could not be executed locally.  
Responses are simulated to demonstrate the system workflow.

---

## 🔮 Future Improvements
- Run on high-performance system
- Integrate real LLM model
- Connect to database for real customer data
- Improve response accuracy

---

## 📌 Conclusion
This project successfully demonstrates chatbot design, prompt engineering, and evaluation methodology in an offline environment