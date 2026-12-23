from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import Analysis, LanguageAttempt, AssessmentAttempt
from app.schemas.contracts import LanguageRequest

router=APIRouter(prefix="/api/language",tags=["Language Assessment"])
PROMPTS={
 "english":["Introduce yourself for a workplace interview.","Write a short email requesting a project status update.","Describe a challenge you faced in a project and how you handled it."],
 "french":["Présentez-vous dans un contexte professionnel.","Écrivez un court courriel pour demander une mise à jour sur un projet.","Décrivez un défi rencontré dans un projet et votre solution."],
 "german":["Stellen Sie sich in einem beruflichen Kontext vor.","Schreiben Sie eine kurze E-Mail und fragen Sie nach einem Projektstatus.","Beschreiben Sie eine Herausforderung in einem Projekt und Ihre Lösung."],
 "spanish":["Preséntese en un contexto profesional.","Escriba un correo breve para solicitar una actualización del proyecto.","Describa un reto de un proyecto y cómo lo resolvió."],
 "hindi":["कार्यस्थल के संदर्भ में अपना परिचय दीजिए।","परियोजना की स्थिति पूछने के लिए एक छोटा ईमेल लिखिए।","किसी परियोजना में आई चुनौती और उसके समाधान का वर्णन कीजिए।"],
 "tamil":["ஒரு பணியிட நேர்காணலுக்காக உங்களை அறிமுகப்படுத்துங்கள்.","ஒரு திட்டத்தின் நிலை குறித்த புதுப்பிப்பைக் கேட்டு ஒரு குறுகிய மின்னஞ்சல் எழுதுங்கள்.","ஒரு திட்டத்தில் சந்தித்த சவாலையும் அதைத் தீர்த்த விதத்தையும் விவரிக்கவும்."]}


@router.get("/options/{analysis_id}")
def language_options(analysis_id:int,db:Session=Depends(get_db),user=Depends(current_user)):
 a=db.query(Analysis).filter(Analysis.id==analysis_id,Analysis.user_id==user.id).first()
 if not a: raise HTTPException(status_code=404,detail="Analysis not found")
 detected=a.profile.get("languages",[])
 # English and Tamil are displayed as resume-detected languages, but are not offered
 # as optional language assessments in this prototype. This rule is configurable.
 assessable=[x for x in detected if x.lower() not in {"english","tamil"} and x.lower() in PROMPTS]
 return {"detected_languages":detected,"assessment_languages":assessable,"default_languages":[x for x in detected if x.lower() in {"english","tamil"}],
         "note":"Languages are extracted from resume text. English and Tamil are shown as detected languages but excluded from optional language assessments in this prototype."}

@router.get("/prompts")
def prompts(language:str):
 key=language.lower()
 if key not in PROMPTS: raise HTTPException(status_code=404,detail="Language prompt set not available")
 return {"language":key,"prompts":PROMPTS[key],"assessment_scope":"Written responses only; not a speaking/listening certification."}

@router.post("/{analysis_id}/submit")
def submit_language(analysis_id:int,payload:LanguageRequest,db:Session=Depends(get_db),user=Depends(current_user)):
 a=db.query(Analysis).filter(Analysis.id==analysis_id,Analysis.user_id==user.id).first()
 if not a: raise HTTPException(status_code=404,detail="Analysis not found")
 lang=payload.language.lower()
 if lang not in PROMPTS: raise HTTPException(status_code=422,detail="Unsupported language")
 if len(payload.answers)!=len(PROMPTS[lang]) or any(not x.strip() for x in payload.answers): raise HTTPException(status_code=422,detail="Answer every prompt before submitting")
 # Transparent heuristic completeness feedback, not a CEFR or fluency grade.
 lengths=[len(x.strip()) for x in payload.answers]
 evaluation={"answered":len(lengths),"total_prompts":len(lengths),"word_counts":[len(x.split()) for x in payload.answers],"completion":"complete","assessment_scope":"Written response completion only. No validated proficiency or CEFR score is assigned."}
 row=LanguageAttempt(analysis_id=a.id,language=lang,answers=payload.answers,evaluation=evaluation)
 db.add(row); db.commit(); db.refresh(row)
 return {"attempt_id":row.id,"language":lang,"completed":True,"evaluation":evaluation,"assessment_note":"Your written responses have been saved. This prototype does not claim a certified language proficiency score."}
