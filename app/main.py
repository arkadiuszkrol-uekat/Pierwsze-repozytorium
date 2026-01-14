from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Person Detection API",
    description="API do liczenia osób na zdjęciach",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def healthcheck():
    return {"status": "ok"}