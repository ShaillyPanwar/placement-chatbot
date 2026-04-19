# Placement Chatbot 
A lightweight chatbot designed to assist students with **placement-related queries** such as company details, eligibility, salary, and recruitment processes.
Built using a **rule-based approach with web fallback**, ensuring fast and consistent responses during demos.

## Features

### Chatbot Capabilities

* Company-specific queries (TCS, Infosys, Wipro, etc.)
* CTC / Salary insights
* CGPA-based eligibility filtering
* Branch eligibility queries
* Interview & selection process details
* Placement statistics (2022–2023)

### Web Search Fallback

* Handles general queries like:

  * “What is Machine Learning?”
  * “Roadmap for Web Development”
* Fetches relevant information when data is not found in the internal database

### Voice Input (Optional)

* Converts speech → text using speech recognition
* Processes voice queries like normal chatbot input

### File Upload Support

* Accepts:

  * `.txt` → extracts text
  * `.pdf` → extracts content
  * `.jpg/.png` → upload acknowledgment
* Can be extended for document-based Q&A

---

## Tech Stack

* **Backend:** FastAPI
* **Language:** Python
* **Speech Recognition:** SpeechRecognition
* **PDF Processing:** PyPDF2
* **API Testing:** Swagger UI (`/docs`)

---

## Project Structure

```
placement-chatbot/
│
├── app.py              # Main FastAPI server
├── logic.py            # Rule-based chatbot logic
├── data.py             # Placement dataset
├── utils.py            # Web search fallback
├── voice.py            # Voice input handling
├── requirements.txt
└── README.md
```

---
## 📂 File Descriptions

### 🔹 `app.py`

The main backend server built using FastAPI.

* Defines all API endpoints:

  * `/chat` → handles chatbot queries
  * `/upload` → handles file uploads (PDF, TXT, Images)
  * `/voice` → processes voice input
* Connects user input with chatbot logic and web fallback

---

### 🔹 `logic.py`

Core brain of the chatbot (rule-based system).

* Matches user queries with predefined patterns
* Handles:

  * Company-specific queries (TCS, Infosys, etc.)
  * CGPA filtering
  * Salary/CTC queries
  * Branch eligibility
  * Selection process
* Returns structured responses from the dataset

---

### 🔹 `data.py`

Contains the internal knowledge base.

* Stores placement data for all companies:

  * CTC, CGPA, stipend
  * Drive dates & deadlines
  * Selection process
  * Placement statistics (2022 & 2023)
* Acts as the primary data source for the chatbot

---

### 🔹 `utils.py`

Handles external web search fallback.

* Triggered when a query is not found in the rule-based system
* Fetches general information (e.g., AI, ML concepts)
* Ensures chatbot can answer beyond placement-related queries

---

### 🔹 `voice.py`

Implements voice input functionality.

* Uses speech recognition to convert audio → text
* Captures microphone input
* Sends converted text to chatbot for processing

---

### 🔹 `requirements.txt`

Lists all dependencies required to run the project.

* FastAPI
* Uvicorn
* SpeechRecognition
* PyPDF2
* Requests
* etc.

---

### 🔹 `README.md`

Project documentation.

* Explains features, setup, usage, and architecture
* Helps users understand and run the project easily

---

## 🧠 How It Works (Flow)

1. User sends input (text / voice / file)
2. Input goes to `app.py`
3. `logic.py` checks if it matches known queries
4. If matched → returns data from `data.py`
5. If not matched → `utils.py` performs web search
6. Response is sent back to the user

---

