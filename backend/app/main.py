from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database.session import Base, engine
from app.api.routes import auth, profile, analyses, assessments, language, recommendations, catalog, results

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="1.0.0", description="CareerIQ modular career intelligence API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
for router in [auth.router, profile.router, analyses.router, assessments.router,
               language.router, recommendations.router, catalog.router, results.router]:
    app.include_router(router)

@app.get("/")
def root():
    return {"name":"CareerIQ API","status":"running","docs":"/docs"}

@app.get("/api/health")
def health():
    return {"status":"healthy"}
