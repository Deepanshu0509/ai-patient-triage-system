from fastapi import FastAPI

from backend.routes.health_routes import router as health_router
from backend.routes.triage_routes import router as triage_router
from backend.routes.report_routes import router as report_router

app = FastAPI(
    title="AI Patient Triage System",
    version="1.0.0"
)

# Register Routes
app.include_router(health_router)
app.include_router(triage_router)
app.include_router(report_router)


@app.get("/")
def root():
    return {
        "message": "AI Patient Triage API is running"
    }