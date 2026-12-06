from fastapi import FastAPI

app = FastAPI(title="HireFlow")


@app.get("/health")
def health():
    return {"status": "ok"}