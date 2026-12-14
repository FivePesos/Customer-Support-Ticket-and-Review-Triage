from fastapi import FastAPI

app = FastAPI(title = "Customer Support Ticket and Review Triage")

@app.get("/health")
async def health_check():
    return{"status":"running"}