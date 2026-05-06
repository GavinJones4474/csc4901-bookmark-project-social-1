from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="Social Service",
    description="Manages the social graph for the Social Bookmarks application",
    version="0.1.0",
)

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "ok", "version": "3.0.0"}