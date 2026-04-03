from fastapi import FastAPI
from app.database import engine, Base
from app.api import routes_transactions, routes_analytics

# Create SQLite database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Tracking System API",
    description="A backend for managing financial records and generating analytics.",
    version="1.0.0"
)

# Register Routers
app.include_router(routes_transactions.router)
app.include_router(routes_analytics.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Finance API. Visit /docs for documentation."}