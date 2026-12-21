# 🤖 AI-Powered Customer Support Agent

### Intelligent Customer Support Automation Using Generative AI and Retrieval-Augmented Generation (RAG)

An AI-powered customer support application designed to automate customer queries and provide intelligent, context-aware responses using Google Gemini and Retrieval-Augmented Generation (RAG).

The application combines a React frontend with a Python FastAPI backend, ChromaDB vector storage and an SQLite database to deliver an interactive customer support experience.

---

## 📌 Project Overview

Traditional customer support systems often require human agents to answer repetitive questions related to refunds, cancellations, shipping and warranty policies.

This project aims to simplify customer support operations by developing an intelligent chatbot that understands customer queries and generates relevant responses using information retrieved from a predefined knowledge base.

The system uses RAG to retrieve relevant information and Google Gemini to generate natural-language responses.

---

## 🎯 Project Objectives

- Automate repetitive customer support queries.
- Provide context-aware and relevant responses.
- Integrate Generative AI into customer support operations.
- Implement Retrieval-Augmented Generation.
- Maintain structured customer and business information.
- Develop an interactive and user-friendly chatbot interface.

---

## ✨ Key Features

- AI-powered conversational customer support.
- Google Gemini API integration.
- Retrieval-Augmented Generation (RAG).
- Knowledge-base document retrieval.
- ChromaDB vector database integration.
- FastAPI backend services.
- React-based interactive frontend.
- SQLite database integration.
- Support for refund, shipping, cancellation and warranty-related queries.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, JavaScript |
| Frontend Build Tool | Vite |
| Backend | Python |
| Backend Framework | FastAPI |
| AI Model | Google Gemini |
| AI Architecture | Retrieval-Augmented Generation (RAG) |
| Vector Database | ChromaDB |
| Database | SQLite |
| API Communication | REST API |
| Development Tools | VS Code, Git, GitHub |

---

## 🏗️ Project Architecture

The application follows a frontend-backend architecture.

### System Workflow

1. Customer enters a query through the React interface.
2. The frontend sends the request to the FastAPI backend.
3. The backend processes the customer query.
4. The RAG service retrieves relevant information from the knowledge base using ChromaDB.
5. Retrieved context is passed to Google Gemini.
6. Gemini generates a context-aware response.
7. The backend returns the response to the frontend.
8. The customer receives the AI-generated answer.

### Architecture Flow

```text
       CUSTOMER
           |
           v
    REACT FRONTEND
           |
           v
      FASTAPI BACKEND
           |
           v
      AI SERVICE
           |
           v
       RAG SERVICE
           |
           v
       CHROMADB
           |
           v
    RETRIEVED CONTEXT
           |
           v
     GOOGLE GEMINI
           |
           v
   GENERATED RESPONSE
           |
           v
     REACT FRONTEND
           |
           v
       CUSTOMER
```

---

## 📂 Project Structure

```text
ai-customer-support-agent/
│
├── backend/
│   ├── knowledge/
│   │   ├── cancellation_policy.txt
│   │   ├── faq.txt
│   │   ├── refund_policy.txt
│   │   ├── shipping_policy.txt
│   │   └── warranty_policy.txt
│   │
│   ├── ai_service.py
│   ├── business_tools.py
│   ├── database.py
│   ├── main.py
│   ├── rag_service.py
│   ├── seed_database.py
│   ├── test_ai.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── package-lock.json
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

Install the following:

- Python
- Node.js and npm
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/VenkatNarender/-AI-Customer-Support-Agent.git
```

Navigate to the project directory:

```bash
cd -AI-Customer-Support-Agent
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your Gemini API key in the local `.env` file according to the environment variable expected by the application.

Start the FastAPI server from the project root:

```bash
python -m uvicorn backend.main:app --reload
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local frontend address displayed in your terminal.

---

## 🧠 AI and RAG Implementation

### Retrieval-Augmented Generation (RAG)

RAG combines information retrieval with Generative AI.

Instead of depending entirely on the model's pre-trained knowledge, the application retrieves relevant information from its knowledge base and uses that information to generate responses.

### Google Gemini Integration

Google Gemini is used to generate natural-language responses based on the retrieved context and customer queries.

### ChromaDB Integration

ChromaDB provides vector storage and similarity-based retrieval for relevant knowledge-base information.

---

## 🗄️ Knowledge Base

The application includes knowledge documents covering:

- Cancellation Policy
- Frequently Asked Questions
- Refund Policy
- Shipping Policy
- Warranty Policy

These documents provide information for answering common customer support questions.

---

## 📸 Application Screenshots

### AI Customer Support Chatbot

![Customer Support Agent](screenshots/customer-support-demo.png)

## 🔮 Future Enhancements

- User authentication and authorization.
- Conversation history management.
- Support for multiple languages.
- Voice-based customer support.
- Customer sentiment analysis.
- Admin dashboard and analytics.
- Cloud deployment.
- Integration with external e-commerce platforms.

---

## 👨‍💻 Developer

**Venkat Narender**

B.Tech – Cyber Security

Areas of Interest:
- Artificial Intelligence
- Generative AI
- Machine Learning
- Python Backend Development
- Full Stack Development

### GitHub Repository

https://github.com/VenkatNarender/-AI-Customer-Support-Agent

---

## 📜 License

This project is developed for educational and practical learning purposes.