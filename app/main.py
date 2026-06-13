from fastapi import FastAPI
import datetime

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Hello DevOps 👋",
        "time": datetime.datetime.utcnow().isoformat()
    }

@app.get("/health")
def health():
    return {"status": "ok"}