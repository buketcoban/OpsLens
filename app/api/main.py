from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="OpsLens")

app.include_router(router)
