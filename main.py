from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "status": "success",
        "message": "Welcome to the GitOps Pipeline! (VERSION 2.0 IS LIVE!)"
    }