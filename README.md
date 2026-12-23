# CareerIQ — Modular Full-Stack Career Intelligence Prototype

CareerIQ is a React + Vite frontend and FastAPI backend for a resume-led career assessment workflow. This repository is organised by page, API route, service, data model and specialist logic module so the team can extend individual features without rewriting a single large file.

## Implemented workflow

1. Register / log in.
2. Upload PDF, DOCX or TXT resume, or paste resume text.
3. Select Target Job Analysis or Career Discovery.
4. Extract resume-mentioned skills and compare them with the selected target role requirements. A missing resume keyword is presented as a profile evidence gap, not proof of inability. The selected target remains the technical assessment target.
5. Complete the role-specific Fresher / College Student assessment: 10 written interview questions, 1 coding task and 1 debugging task for Python, Java, Frontend, Data Analyst or QA Automation. Free-text responses are saved for review and are not falsely presented as automatically graded.
6. Complete an optional written language assessment using eligible additional languages detected in the resume. English and Tamil are displayed as detected languages but excluded from optional language assessment in this prototype; this rule can be changed.
7. View a combined report containing a resume-skill pie chart, assessment submission status, target-role roadmap, learning resources and assessment history.
8. Open Jobs and Learning pages for analysis-linked recommendations. Job cards provide skill-prioritised searches on LinkedIn; they are not individually verified vacancy records.

## Important prototype boundaries

- Resume skill extraction uses a deterministic keyword catalogue. It is not a full semantic resume parser.
- The language module stores written answers and completion evidence. It does **not** assign a validated CEFR level or claim speaking/listening proficiency.
- Job recommendations currently create role- and skill-matched external LinkedIn job searches. They are not a live API feed and do not guarantee that each vacancy is currently open.
- Course links are curated public resources, not a live course catalogue.
- The fresher assessment stores written interview, coding and debugging answers. It does not automatically grade free-text responses. Add a reviewed rubric or safe execution service before assigning proficiency scores. The coding assessment is not an isolated secure code execution sandbox.
- The current question bank contains the five supplied Fresher / College Student role packs. Higher experience-tier question packs and manager-configurable tier assignment are planned extensions, not completed features.
- Assessment timers are guidance in this prototype; strict server-side timing and anti-cheat controls require additional implementation.
- Specialist modules are Python services/functions coordinated by an orchestrator. Do not describe them as autonomous CrewAI agents unless CrewAI is actually integrated and configured.
- The database defaults to SQLite for local development. PostgreSQL can be configured through `DATABASE_URL`.

## Requirements

- Python 3.11+ recommended
- Node.js 20+ and npm
- VS Code (optional)

## Backend setup (Windows PowerShell)

```powershell
cd backend
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Backend: `http://127.0.0.1:8000`  
Swagger API documentation: `http://127.0.0.1:8000/docs`

If PowerShell activation is blocked, use `cmd` and run `.venv\\Scripts\\activate.bat`, or invoke `.venv\\Scripts\\python.exe` directly.

## Frontend setup

Open a second terminal:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Frontend: `http://localhost:5173`

Set `VITE_API_URL=http://127.0.0.1:8000` in `frontend/.env` if the API is hosted elsewhere.

## Database configuration

`backend/.env.example` contains a SQLite default. For PostgreSQL, set for example:

```env
DATABASE_URL=postgresql+psycopg://careeriq:your_password@localhost:5432/careeriq
```

Install `psycopg[binary]` in the backend environment when using PostgreSQL. For production, use Alembic migrations, managed secrets, HTTPS, secure file storage, rate limiting and a production database. `create_all()` is retained for the local prototype only.

## Test

```powershell
cd backend
python -m pytest -q
```

Then test manually: create account → resume analysis → confirm target → technical assessment → language assessment → results → jobs / learning.

## Main structure

```text
CareerIQ_Complete_Modular_FullStack/
├── frontend/
│   ├── src/components/       # shared layout and reusable UI
│   ├── src/context/          # authentication context
│   ├── src/layouts/          # authenticated app layout
│   ├── src/pages/            # dashboard, resume, tests, results, jobs, learning
│   ├── src/services/         # API client
│   └── src/styles/           # global design system
├── backend/
│   ├── app/agents/           # profile, job, assessment, career and learning logic
│   ├── app/api/routes/       # versioned-by-prefix REST route modules
│   ├── app/core/             # configuration and security
│   ├── app/database/         # SQLAlchemy session
│   ├── app/models/           # persistent entities
│   ├── app/schemas/          # request contracts
│   └── app/services/         # resume parsing and domain services
├── docs/                     # overview and architecture notes
└── PROJECT_MANIFEST.json
```

## Fresher assessment question bank

Editable reference packs are provided in `backend/app/data/question_bank/fresher/` for Python Developer, Java Developer, Frontend Developer, Data Analyst and QA Automation Engineer. Each pack contains 10 interview prompts with interviewer expectations, one coding question and one debugging question. The API assessment service currently serves the matching pack for the selected role. The expectation/evaluation guidance is not sent to the candidate. Written answers are persisted; automatic grading is intentionally not claimed.

## Role mismatch handling

When a target role is selected and a job description is supplied, the backend attempts to identify the JD role from its explicit title or a distinctive skill combination. If it differs from the selected role, the UI displays a warning and offers **Keep selected role** or **Switch to JD role**. Role detection is a prototype heuristic and should be reviewed for ambiguous descriptions.
