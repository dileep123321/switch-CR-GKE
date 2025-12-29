from fastapi import FastAPI
from app.health import health_check

app = FastAPI()

@app.get("/health")
def health():
    return health_check()
