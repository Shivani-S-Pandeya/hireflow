from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import text
from app.db import engine

app = FastAPI(title="HireFlow")

@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))   # the smallest possible question
        return {"status": "ok", "db": "ok"}
    except Exception:
        return JSONResponse(status_code=503,
                            content={"status": "degraded", "db": "unreachable"})