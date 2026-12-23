from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import Analysis,AssessmentAttempt,LanguageAttempt
from app.agents.career_recommendation import recommend_roles
from app.agents.learning_recommendation import recommend_learning

router=APIRouter(prefix="/api/results",tags=["Results"])
@router.get("/{analysis_id}")
def results(analysis_id:int,db:Session=Depends(get_db),user=Depends(current_user)):
 a=db.query(Analysis).filter(Analysis.id==analysis_id,Analysis.user_id==user.id).first()
 if not a: raise HTTPException(status_code=404,detail="Analysis not found")
 attempts=db.query(AssessmentAttempt).filter(AssessmentAttempt.analysis_id==analysis_id,AssessmentAttempt.status=="submitted").order_by(AssessmentAttempt.attempt_number).all()
 langs=db.query(LanguageAttempt).filter(LanguageAttempt.analysis_id==analysis_id).order_by(LanguageAttempt.created_at.desc()).all()
 latest=attempts[-1].results if attempts else None
 lang=langs[0] if langs else None
 roles=recommend_roles(a.profile,latest,a.target_role)
 learning=recommend_learning(a.profile,a.requirements)
 return {"analysis_id":a.id,"mode":a.mode,"target_role":a.target_role or a.detected_role,"detected_role":a.detected_role,
 "profile":a.profile,"requirements":a.requirements,"assessment":latest,
 "technical_completed":bool(latest),"language_completed":bool(lang),
 "language_assessment":{"language":lang.language,"evaluation":lang.evaluation} if lang else None,
 "attempt_history":[{"attempt":x.attempt_number,"score":x.results.get("score")} for x in attempts],
 "career_recommendations":roles,"learning":learning,
 "readiness_score":latest.get("score") if latest and latest.get("score") is not None else None,
 "assessment_completion_percent":latest.get("completion_percent") if latest else None,
 "assessment_evaluation_status":latest.get("evaluation_status") if latest else "not_started",
 "readiness_note":latest.get("note", "Written responses submitted; proficiency score pending evaluation.") if latest else "Complete the technical assessment to see your results."}
