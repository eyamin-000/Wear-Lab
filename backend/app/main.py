from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app = FastAPI(title="Wear-Lab BFF API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[f"http://localhost:{settings.wearlab_frontend_port}"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "wear-lab-bff",
        "open_wearables_target": settings.ow_base_url,
        "api_key_configured": bool(
            settings.ow_api_key
            and settings.ow_api_key != "replace-with-your-open-wearables-api-key"
        ),
    }
