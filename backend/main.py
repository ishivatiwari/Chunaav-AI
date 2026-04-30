import os
import logging
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from routers import chat, journey, timeline

# Google Cloud Logging
try:
    import google.cloud.logging
    client = google.cloud.logging.Client()
    client.setup_logging()
    logging.info("Google Cloud Logging initialized")
except ImportError:
    logging.basicConfig(level=logging.INFO)
    logging.info("Google Cloud Logging not available, using standard logging")

load_dotenv()

# Rate Limiter
limiter = Limiter(key_func=get_remote_address)
app = FastAPI(title="Chunaav AI API", version="1.0.0")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Security Headers Middleware
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:;"
    return response

# CORS configuration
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
@limiter.limit("5/minute")
async def health_check(request: Request):
    return {"status": "ok", "version": "1.0.0", "environment": os.getenv("ENVIRONMENT", "development")}


# Serve built React frontend
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
if os.path.isdir(STATIC_DIR):
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")


from fastapi.responses import FileResponse, JSONResponse

@app.exception_handler(404)
async def custom_404_handler(request: Request, exc):
    # SPA fallback
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.isdir(STATIC_DIR) and os.path.isfile(index_path):
        return FileResponse(index_path)
    return JSONResponse(status_code=404, content={"message": "Not Found"})
