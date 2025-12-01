from fastapi import FastAPI

from backend.api import routes_speech, routes_agent

app = FastAPI(title="Nova Voice AI")

app.include_router(routes_speech.router, prefix="/speech", tags=["speech"])
app.include_router(routes_agent.router, prefix="/agent", tags=["agent"])

@app.get("/ping")
async def ping():
    return {"status": "ok"}
