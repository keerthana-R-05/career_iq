from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import Analysis, AssessmentAttempt
from app.agents.career_recommendation import recommend_roles
from app.agents.learning_recommendation import recommend_learning

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])

@router.get("/{analysis_id}")
def recommendations(analysis_id:int, db:Session=Depends(get_db), user=Depends(current_user)):
    a = db.query(Analysis).filter(Analysis.id==analysis_id, Analysis.user_id==user.id).first()
    if not a: raise HTTPException(status_code=404, detail="Analysis not found")
    attempts = db.query(AssessmentAttempt).filter(AssessmentAttempt.analysis_id==analysis_id,
                                                  AssessmentAttempt.status=="submitted").all()
    latest = attempts[-1].results if attempts else None
    return {"career_roles":recommend_roles(a.profile, latest, a.target_role),
            "learning":recommend_learning(a.profile, a.requirements),
            "assessment_evidence":latest,
            "assessment_status":"completed" if latest else "not_completed"}
