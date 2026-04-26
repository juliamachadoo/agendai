from fastapi import FastAPI

app = FastAPI(title="AGENDai API")

@app.get("/health")
def health():
    return {"status": "ok"}