import os
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from routers import chat, journey, timeline

load_dotenv()

app = FastAPI(title="Chunaav AI API", version="1.0.0")

# Allow CORS for local development and deployed frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API routes
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(journey.router, prefix="/api/journey", tags=["journey"])
app.include_router(timeline.router, prefix="/api/timeline", tags=["timeline"])


@app.get("/health")
def health_check():
    return {"status": "ok", "version": "1.0.0"}


# Serve built React frontend (for Docker/Cloud Run deployment)
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
if os.path.isdir(STATIC_DIR):
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")


@app.exception_handler(404)
async def custom_404_handler(request: Request, exc):
    # SPA fallback: serve index.html for client-side routes
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.isdir(STATIC_DIR) and os.path.isfile(index_path):
        return FileResponse(index_path)
    return {"message": "Not Found"}
