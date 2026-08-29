##### **An autonomous personal AI assistant powered by an n8n workflow engine, Google Gemini AI, and live web search tools, paired with a custom interactive Python Streamlit chat interface.**





**# Autonomous Personal AI Assistant (n8n + Streamlit + Gemini)**



**An autonomous personal AI assistant built using a hybrid architecture of low-code orchestration (\*\*n8n\*\*), Google's \*\*Gemini AI\*\*, live web search, and custom tool integrations, paired with an interactive Python \*\*Streamlit\*\* user interface.**



**## Features**

**- \*\*Interactive UI:\*\* A clean, responsive chat web application built with Python and Streamlit.**

**- \*\*Workflow Automation:\*\* Low-code agent orchestration handled via n8n webhook nodes.**

**- \*\*Advanced LLM Core:\*\* Powered by Google Gemini for intelligent reasoning, text generation, and tool usage.**

**- \*\*Extensible Tooling:\*\* Capable of running live web lookups, handling memory sessions, and executing automated tasks.**



**## Tech Stack**

**- \*\*Orchestration:\*\* n8n (Docker)**

**- \*\*AI/LLM:\*\* Google Gemini API**

**- \*\*Front-end:\*\* Python, Streamlit**

**- \*\*Communication:\*\* HTTP Requests, Webhooks**



**## Project Structure**

**```text**

**├── app.py              # Streamlit chat interface and webhook bridge**

**├── requirements.txt    # Python dependencies**

**├── workflow.json       # Exported n8n workflow blueprint**

**└── README.md           # Project documentation**



### **Getting Started:**



#### **Prerequisites :**

**Python 3.8+ installed on your machine**



**n8n instance running locally (via Docker or desktop)**



#### **Installation \& Setup:**



**1.Clone the repository:**



**Bash**

**git clone \[https://github.com/aary-g/personal-ai-assistant.git](https://github.com/aary-g/personal-ai-assistant.git)**

**cd personal-ai-assistant**



**2.Install dependencies:**



**Bash**

**pip install -r requirements.txt**



**3.Import n8n Workflow:**



* **Open your local n8n dashboard.**



* **Import the workflow.json file into your canvas.**



* **Configure your Gemini API credentials and activate the webhook.**



**4.Run the Streamlit App:**



**Bash**

**streamlit run app.py**



**5.Interact with your Assistant:**



**Open the local URL provided in your terminal (usually http://localhost:8501) to start chatting with your personal AI assistant!**

