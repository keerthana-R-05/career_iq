from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import Analysis, AssessmentAttempt
from app.schemas.contracts import AnswerRequest
from app.agents.skill_assessment import questions_for, score_answers

router = APIRouter(prefix="/api/assessments", tags=["Assessments"])

def owned_analysis(analysis_id, db, user):
    row = db.query(Analysis).filter(Analysis.id==analysis_id, Analysis.user_id==user.id).first()
    if not row: raise HTTPException(status_code=404, detail="Analysis not found")
    return row

@router.post("/{analysis_id}/start")
def start_attempt(analysis_id:int, db:Session=Depends(get_db), user=Depends(current_user)):
    analysis = owned_analysis(analysis_id, db, user)
    previous = db.query(AssessmentAttempt).filter(AssessmentAttempt.analysis_id==analysis_id).count()
    attempt = AssessmentAttempt(analysis_id=analysis_id, attempt_number=previous+1)
    db.add(attempt); db.commit(); db.refresh(attempt)
    role = analysis.target_role or analysis.detected_role
    return {"attempt_id":attempt.id,"attempt_number":attempt.attempt_number,"questions":questions_for(role),
            "assessment_type":"fresher_written_interview_coding_debug","time_limit_seconds_per_mcq":60}

@router.post("/{attempt_id}/submit")
def submit_attempt(attempt_id:int, payload:AnswerRequest, db:Session=Depends(get_db), user=Depends(current_user)):
    attempt = db.query(AssessmentAttempt).join(Analysis).filter(
        AssessmentAttempt.id==attempt_id, Analysis.user_id==user.id).first()
    if not attempt: raise HTTPException(status_code=404, detail="Attempt not found")
    if attempt.status == "submitted":
        return {"attempt_id":attempt.id,"results":attempt.results,"status":"submitted"}
    role = attempt.analysis.target_role or attempt.analysis.detected_role
    required_ids = [f"interview_{i}" for i in range(1, 11)] + ["coding", "debug"]
    missing = [qid for qid in required_ids if not str(payload.answers.get(qid, "")).strip()]
    if missing:
        raise HTTPException(status_code=422, detail=f"Please answer all {len(missing)} remaining question(s).")
    result = score_answers(role, payload.answers)
    attempt.answers = payload.answers
    attempt.results = result
    attempt.status = "submitted"
    attempt.submitted_at = datetime.utcnow()
    db.commit()
    return {"attempt_id":attempt.id,"status":attempt.status,"results":result}

@router.get("/{analysis_id}/history")
def history(analysis_id:int, db:Session=Depends(get_db), user=Depends(current_user)):
    owned_analysis(analysis_id, db, user)
    rows = db.query(AssessmentAttempt).filter(AssessmentAttempt.analysis_id==analysis_id).order_by(AssessmentAttempt.attempt_number).all()
    return [{"attempt_id":r.id,"attempt_number":r.attempt_number,"status":r.status,
             "score":r.results.get("score") if r.results else None,
             "created_at":r.created_at.isoformat()} for r in rows]
