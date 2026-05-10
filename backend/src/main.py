from fastapi import FastAPI


app = FastAPI(
    title="Spendid API",
    description="API for Spendid",
    version="0.1.0"
)


@app.get("/health")
def health():
    return {"status": "OK"}