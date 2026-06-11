# AI-Powered Interview Preparation Platform - Documentation

This document provides a detailed overview of the system architecture, file structure, database schema, and the connection flow between the React frontend and Django REST Framework (DRF) backend.

---

## 1. Project Architecture Overview

The platform is designed as a unified Single Page Application (SPA). The frontend is built with React (Vite) and compiles into static production assets. The Django backend serves these static assets in addition to exposing a RESTful API.

### Connection Architecture Flow

```mermaid
sequenceDiagram
    participant Browser as Candidate Browser
    participant React as React Frontend (Vite)
    participant Django as Django Backend (DRF)
    participant DB as SQLite Database
    participant Gemini as Gemini AI API

    Browser->>React: Click "Start Simulation" (Mock Interview)
    React->>Django: GET /api/mock-interviews/?type=OnlineAssessment
    Django->>DB: Query MCQs & Coding tasks
    DB-->>Django: Return matching questions
    Django-->>React: 200 OK (Questions JSON)
    React-->>Browser: Render Monaco Editor & MCQ Option Cards

    Browser->>React: Click "Submit Interview"
    React->>Django: POST /api/mock-interviews/ (Answers + Question IDs)
    Django->>DB: Fetch question schemas & test cases
    DB-->>Django: Return answers/test cases
    
    rect rgb(30, 40, 60)
        Note over Django,Gemini: Evaluation Stage
        Django->>Django: Run automated Code tests / MCQ checks
        Django->>Gemini: POST enriched prompt (code, correct answers, test cases)
        Gemini-->>Django: Return grading JSON (scores, AI critiques)
    end

    Django-->>React: Return Evaluation Summary (Score, critique)
    React-->>Browser: Render results screen with passed questions count
```

---

## 2. File Directory Structure

Below is the directory structure of the project. Generated folders like `.git`, `node_modules`, `venv`, `dist`, and `staticfiles` are omitted for clarity.

```
ai-interview-platform/
│
├── build.ps1                       # Compiles React code & runs Django collectstatic
├── start.ps1                       # Installs dependencies & runs frontend/backend dev environments
│
├── backend/                        # Django REST Framework Web API
│   ├── manage.py                   # Django CLI utility
│   │
│   ├── core/                       # Core Configuration Layer
│   │   ├── __init__.py
│   │   ├── settings.py             # Database, templates, static files config
│   │   ├── urls.py                 # Main url routing & React SPA catch-all
│   │   ├── views.py                # Serves built SPA index.html
│   │   └── wsgi.py / asgi.py
│   │
│   └── api/                        # Platform API Logic
│       ├── admin.py
│       ├── models.py               # Database tables: User, Question, Submission, Recommendation
│       ├── serializers.py          # Serializes models to JSON format
│       ├── views.py                # API Viewsets: Auth, Question Bank, Submissions, Mock Interview
│       ├── urls.py                 # Endpoint router: /questions, /submissions, /mock-interviews
│       ├── runner.py               # Code Runner (Python, JS, SQL, HTML/CSS)
│       ├── ai_service.py           # Gemini AI Interactivity (Grader & Recommendations)
│       │
│       └── management/             # Custom CLI commands
│           └── commands/
│               ├── seed_db.py      # Seeds base 180 questions (MCQs & python coding)
│               └── seed_extra.py   # Seeds 59 extra coding questions (10+ per topic)
│
└── frontend/                       # React client application (Vite)
    ├── package.json                # NPM configuration
    ├── vite.config.js              # Vite compiler config
    ├── index.html                  # Shell HTML
    │
    ├── public/                     # Global static public files
    │   └── favicon.svg
    │
    └── src/                        # React Source Code
        ├── App.jsx                 # Routing wrapper, sidebar, and light/dark theme toggle
        ├── App.css
        ├── index.css               # Core styling tokens, Glassmorphism, and light mode overrides
        ├── main.jsx                # DOM attachment entry
        ├── config.js               # Axios client instance with JWT refresh interceptors
        │
        └── pages/                  # Route Pages
            ├── Dashboard.jsx       # User stats KPI counts, SVG daily chart, and AI recommendation plan
            ├── QuestionsList.jsx   # Interactive list of coding & MCQ practice tasks with filters
            ├── CodingPractice.jsx  # Split-screen IDE: Monaco Editor, select language dropdown, console
            ├── MockInterview.jsx   # timed three-round simulator (MCQs, Coding, Text), setup, and results
            ├── Login.jsx           # Sign in page
            ├── Register.jsx        # Account registration
            └── AdminDashboard.jsx  # Admin analytics & user submission list
```

---

## 3. Frontend-Backend Connection Details

The frontend and backend communicate securely using **REST APIs** authenticated via **JSON Web Tokens (JWT)**.

### Axios API Client Interceptor Configuration (`config.js`)
All communication from React is routed through the custom Axios client. It automates authentication:

1. **Automatic Bearer Header Injection**:
   - Before any HTTP request is dispatched, a request interceptor checks `localStorage` for `accessToken`.
   - If present, it attaches it to the header: `Authorization: Bearer <accessToken>`.
2. **Auto JWT Token Refresh**:
   - A response interceptor monitors errors. If a request returns a `401 Unauthorized` status (indicating token expiration), it intercepts it.
   - It pauses the request, calls `/api/auth/login/refresh/` using the stored `refreshToken`, updates `localStorage` with the new access token, and retries the original request transparently.
   - If the refresh token is also expired, it signs the user out and redirects to `/login`.

---

## 4. Question Database Schema

The database model is defined in `backend/api/models.py`.

```mermaid
erDiagram
    User ||--o{ Submission : submits
    User ||--o{ Recommendation : receives
    Question ||--o{ Submission : has
    
    User {
        int id PK
        string email
        string name
        string role "candidate | admin"
    }

    Question {
        int id PK
        string title
        string description
        string topic "Python | SQL | HTML | CSS | React | etc."
        string difficulty "Easy | Medium | Hard | Extreme Hard"
        string question_type "coding | multiple_choice | text"
        json test_cases "Inputs and Outputs list"
        string answer "Starter code + separator + correct solution"
    }

    Submission {
        int id PK
        int user_id FK
        int question_id FK
        string code
        string language "python | javascript | sql | html | css"
        string output "execution stdout / compile error log"
        string status "passed | failed | compile_error | runtime_error"
        float score "percentage correct"
        float execution_time
    }

    Recommendation {
        int id PK
        int user_id FK
        string topic
        string recommendation "Markdown study plan"
    }
```

### Seeding Command details
- **Base Seeding (`python manage.py seed_db`)**: Wipes the database and loads 180 base questions (15 questions for each of the 12 topics). All conceptual questions are represented as structured MCQs, while coding questions are added for all engineering topics.
- **Extra Seeding (`python manage.py seed_extra`)**: Appends 59 additional coding challenges across the 9 technical subjects (JavaScript, React, Django, SQL, HTML, CSS, Data Structures, Algorithms) so that every language topic has at least 10–12 coding problems available.
