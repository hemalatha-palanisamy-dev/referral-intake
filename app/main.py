from fastapi import FastAPI
from app import models  # loads model classes so their tables register with Base.metadata

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "OK"}
