from fastapi import FastAPI

app = FastAPI(title="Items Service")

@app.get("/health")
def health():
    return {"status": "ok", "service": "items-service"}