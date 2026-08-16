from fastapi import FastAPI

from fastapi_auth.routers import auth


app = FastAPI(
    title="FastAPI Auth API",
    description="Authentication API using FastAPI and Supabase",
    version="1.0.0",
)


app.include_router(auth.router)


@app.get("/")
def root():
    return {
        "message": "FastAPI Auth API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "supabase": "configured",
    }