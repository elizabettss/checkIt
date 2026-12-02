from fastapi import FastAPI

app = FastAPI(title="Knowledge Base Service")

@app.get("/health")
def health():
    return {"status": "ok", "service": "knowledge-base-service"}