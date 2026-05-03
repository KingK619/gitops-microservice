from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "status": "success",
        "message": "Hello from the FULLY AUTOMATED GitOps Pipeline! (Version 3.0)"
    }