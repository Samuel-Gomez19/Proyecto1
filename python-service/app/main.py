from fastapi import FastAPI

app = FastAPI(
    title="Proyecto1 - Python Mining Service",
    description="Microservicio para minado y procesamiento de datos, consumido por Proyecto1.API",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "python-mining-service"}