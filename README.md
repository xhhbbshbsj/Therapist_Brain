# Vaidya Companion AI (Therapist_Brain v2.5)

An intelligent, full-stack mental health companion designed for students. It utilizes real-time facial expression recognition and cloud-based LLM inference to provide empathetic, Cognitive Behavioral Therapy (CBT) informed guidance.

## 🚀 Architecture Overview

The system consists of a Vite/React frontend that performs real-time client-side emotion detection, communicating with a FastAPI Python backend. The backend manages conversation history using SQLite and generates empathetic advice using Groq's cloud-hosted Llama-3.1 model.

```mermaid
graph TD
    subgraph Frontend [Client-Side Browser]
        UI[React UI]
        FaceAPI[face-api.js<br>Emotion Detection]
        UI <--> FaceAPI
    end

    subgraph Backend [FastAPI Server]
        API[FastAPI Endpoints]
        Memory[Memory Module<br>SQLite DB]
        AI[AI Models Module]
        API <--> Memory
        API <--> AI
    end
    
    subgraph Cloud [External Services]
        Groq[Groq API<br>Llama-3.1-8b-instant]
    end

    UI -- HTTP POST /api/get-advice --> API
    UI -- HTTP GET /api/history --> API
    AI -- API Request --> Groq
```

## 🛠️ Key Features

* **Real-time Mood Tracking**: Local browser-based vision processing (WebGL accelerated) via `face-api.js` for privacy-first emotion detection.
* **CBT-Informed AI Guidance**: Uses targeted system prompts powered by Llama-3.1 via Groq API to ensure advice is structured, actionable, and clinically relevant.
* **Persistent Analytics**: SQLite-backed session logs store emotional history, viewable in a historical analytics dashboard.
* **Modern Stack**: Fast, responsive React frontend built with Vite, backed by a highly concurrent FastAPI backend.

## 📁 Project Structure

```text
Therapist_Brain_v2/
├── archive_v1/               # Original v1 implementation (Local Python/CLI based)
│   ├── BRAIN/                # Local model storage / logic
│   ├── mental_health_ai.py   # Core logic script for v1
│   ├── therapist_local.py    # Local inference setup for v1
│   └── requirements.txt      # v1 dependencies
├── backend/                  # v2 Python FastAPI application
│   ├── ai_models.py          # Groq LLM integration and CBT prompting
│   ├── main.py               # API routing and CORS configuration
│   ├── memory.py             # SQLite database operations
│   └── requirements.txt      # v2 Backend dependencies
├── frontend/                 # v2 React & Vite application
│   ├── src/                  # React components, styles, and logic
│   ├── public/               # Static assets (including face-api models)
│   ├── package.json          # Frontend dependencies
│   └── vite.config.js        # Vite configuration
└── README.md                 # Project documentation
```

## ⚙️ Installation & Setup

### Prerequisites

* Node.js (v18+)
* Python (3.8+)
* [Groq API Key](https://console.groq.com/keys)

### 1. Backend Setup

```bash
cd backend

# Create and activate a virtual environment
python -m venv venv
# On Windows use: venv\Scripts\activate
# On Linux/Mac use: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create environment file for API Key
echo GROQ_API_KEY=your_api_key_here > .env
```

### 2. Frontend Setup

```bash
cd frontend

# Install Node dependencies
npm install
```

## 🚀 Running the Application

You will need two terminal windows to run both the frontend and backend simultaneously.

### Terminal 1: Start the Backend Server

```bash
cd backend
venv\Scripts\activate
uvicorn main:app --reload
```

*The backend API will be available at `http://localhost:8000`*

### Terminal 2: Start the Frontend Development Server

```bash
cd frontend
npm run dev
```

*The frontend application will be available at `http://localhost:5173`*

## 🔌 API Reference

| Method | Endpoint | Description | Payload/Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Health check endpoint | `{"status": "Online", "module": "v2_upgraded"}` |
| `POST` | `/api/get-advice` | Submits detected emotion and returns AI advice | Request: `{"emotion": "sad"}` - Response: `{"emotion": "sad", "advice": "..."}` |
| `GET` | `/api/history` | Fetches the latest 10 interaction logs | Response: `[{"timestamp": "...", "emotion": "...", "ai_response": "..."}]` |
