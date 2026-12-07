from fastapi import FastAPI

APP_VERSION = "1.0.0"

app = FastAPI(title="Azure CI/CD Pipeline")


@app.get("/")
def welcome():
    return {"message": "Welcome!"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {"version": APP_VERSION}