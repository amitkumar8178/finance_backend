from fastapi import Header, HTTPException, Depends
from app.database import SessionLocal

# Database session generator
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Simulated Role-Based Access Control via HTTP Headers
def require_role(allowed_roles: list[str]):
    def role_checker(x_user_role: str = Header(default="viewer")):
        if x_user_role.lower() not in allowed_roles:
            raise HTTPException(
                status_code=403, 
                detail=f"Access denied. Required roles: {', '.join(allowed_roles)}. Your role: {x_user_role}"
            )
        return x_user_role.lower()
    return role_checker