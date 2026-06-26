# 🏥 Medical AI Assistant

An AI-powered Medical Assistant that analyzes a conversation between a doctor and a patient and automatically generates a structured medical report using **OpenAI GPT-4o Mini** and **LangChain**.

---

## 📌 Project Overview

This application reads a doctor-patient conversation from a text file, sends it to an OpenAI Large Language Model (LLM), and generates a professional medical summary.

The generated report includes:

* ✅ Chief Complaint
* ✅ Symptoms
* ✅ Duration of Symptoms
* ✅ Medical History
* ✅ Current Medications
* ✅ Allergies
* ✅ Possible Medical Conditions (Differential Diagnosis)
* ✅ Recommended Diagnostic Tests
* ✅ Recommended Specialist
* ✅ Urgency Level
* ✅ Lifestyle Recommendations
* ✅ Follow-up Advice
* ✅ Medical Disclaimer

The report is automatically saved as **output_report.txt**.

---

## 🚀 Features

* Analyze doctor-patient conversations
* Extract important clinical information
* Generate a professional medical report
* Save reports automatically
* Uses OpenAI GPT-4o Mini
* Simple and easy to understand project structure

---

## 🛠️ Technologies Used

* Python 3.12
* LangChain
* OpenAI GPT-4o Mini
* python-dotenv

---

## 📂 Project Structure

```
Medical-AI-Assistant/
│
├── main.py
├── prompts.py
├── input.txt
├── output_report.txt
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Medical-AI-Assistant.git
```

Go to the project folder:

```bash
cd Medical-AI-Assistant
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file:

```text
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 📝 Sample Input

```
Doctor: Good morning. What brings you here today?

Patient: I have had fever for four days.

Doctor: Any other symptoms?

Patient: Dry cough, headache and body pain.

Doctor: Any previous illnesses?

Patient: Diabetes.
```

---

## 📋 Sample Output

```
Chief Complaint:
Fever

Symptoms:
• Fever
• Dry Cough
• Headache
• Body Pain

Possible Conditions:
• Influenza
• COVID-19
• Viral Upper Respiratory Infection

Recommended Tests:
• CBC
• CRP
• Chest X-Ray

Urgency:
Medium
```

---

## ⚠️ Disclaimer

This application is intended for educational and learning purposes only.

The generated report is **not a medical diagnosis** and should not replace advice from a qualified healthcare professional.

---

## 👨‍💻 Author

**M. Thirupathi**

MBA in Business Analytics

Aspiring AI Engineer

GitHub: https://github.com/thirupathi3333

