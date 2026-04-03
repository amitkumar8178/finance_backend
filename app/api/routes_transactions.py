from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.api.dependencies import get_db, require_role
from app.schemas.transaction import TransactionCreate, TransactionResponse
from app.services import crud_transactions

router = APIRouter(prefix="/transactions", tags=["Transactions"])

@router.post("/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_new_transaction(
    transaction: TransactionCreate, 
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin"])) # Only Admin can create
):
    return crud_transactions.create_transaction(db, transaction)

@router.get("/", response_model=List[TransactionResponse])
def read_transactions(
    skip: int = 0, 
    limit: int = 100,
    type: Optional[str] = None,
    category: Optional[str] = None,
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["viewer", "analyst", "admin"])) # Everyone can view
):
    return crud_transactions.get_transactions(db, skip, limit, type, category)

@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_transaction(
    transaction_id: int, 
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin"])) # Only Admin can delete
):
    success = crud_transactions.delete_transaction(db, transaction_id)
    if not success:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return None