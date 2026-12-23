from fastapi import APIRouter, Depends
from app.api.deps import current_user
router = APIRouter(prefix="/api/profile", tags=["Profile"])

@router.get("/me")
def me(user=Depends(current_user)):
    return {"id":user.id,"name":user.name,"email":user.email}
