from fastapi import FastAPI

app = FastAPI(title="EulerCompat API")

@app.get("/health")
def health():
    return {"status": "ok"}
