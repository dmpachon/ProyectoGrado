from fastapi import FastAPI

app = FastAPI(
    title="API Reportes de Energía Tocancipá",
    version="1.0",
)

@app.get("/status")
def status():
    return {"status": "API operativa", "version": "1.0"}
