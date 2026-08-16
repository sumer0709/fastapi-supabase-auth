from fastapi import FastAPI

from fastapi_auth.supabase_client import supabase


app = FastAPI(
    title="FastAPI Auth API",
    description="Authentication API using FastAPI and Supabase",
    version="1.0.0",
)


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