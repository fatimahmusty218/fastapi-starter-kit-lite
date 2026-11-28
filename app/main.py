from fastapi import FastAPI

app = FastAPI(title="FastAPI Starter Kit (Lite Preview)")


@app.get("/health")
def health_check():
    return {"status": "ok"}
