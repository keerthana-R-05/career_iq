# CareerIQ Architecture

```text
React + Vite
  ├── Layout / Navigation
  ├── Pages (Dashboard, Resume, Assessments, Results, Jobs, Learning, Account)
  └── API service layer
          |
          v
FastAPI
  ├── API Routers
  ├── Agent Orchestrator
  │    ├── Job Requirement Analysis
  │    ├── Candidate Profile Analysis
  │    ├── Skill Assessment
  │    ├── Career & Job Recommendation
  │    └── Learning Recommendation
  ├── Domain Services
  ├── Schemas
  ├── SQLAlchemy Models / Repositories
  └── SQLite or PostgreSQL
```

## Backend layering
- `api/routes`: HTTP request/response handling.
- `agents`: orchestration and specialist analysis modules.
- `services`: business logic and integrations.
- `models`: persistence models.
- `schemas`: API validation contracts.
- `database`: engine, session and initialisation.

## Frontend layering
- `pages`: route-level screens.
- `components`: reusable UI elements.
- `layouts`: application shell and navigation.
- `services`: API calls.
- `context`: authentication state.
- `styles`: global design tokens and styles.
