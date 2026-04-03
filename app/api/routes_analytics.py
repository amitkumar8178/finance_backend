from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, require_role
from app.services import analytics

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/summary")
def read_financial_summary(
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["analyst", "admin"])) # Viewer cannot see full analytics
):
    return analytics.get_financial_summary(db)