from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.transaction import Transaction

def get_financial_summary(db: Session):
    # Calculate totals using DB aggregates
    income = db.query(func.sum(Transaction.amount)).filter(Transaction.type == "income").scalar() or 0.0
    expense = db.query(func.sum(Transaction.amount)).filter(Transaction.type == "expense").scalar() or 0.0
    
    # Calculate category breakdown
    category_totals = db.query(
        Transaction.category, 
        func.sum(Transaction.amount).label("total")
    ).group_by(Transaction.category).all()
    
    breakdown = {cat: total for cat, total in category_totals}

    return {
        "total_income": income,
        "total_expenses": expense,
        "current_balance": income - expense,
        "category_breakdown": breakdown
    }