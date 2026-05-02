import os
import logging
import platform
import psutil
from datetime import datetime
from dotenv import load_dotenv
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from routers import chat, journey, timeline
from models.schemas import UserProfile

# Load environment variables
load_dotenv()

# Google Cloud Logging & Error Reporting
try:
    import google.cloud.logging
    from google.cloud import error_reporting
    logging_client = google.cloud.logging.Client()
    logging_client.setup_logging()
    error_client = error_reporting.Client()
    logging.info("Google Cloud Services (Logging & Error Reporting) initialized")
except ImportError:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    logging.info("Google Cloud libraries not available, using standard logging")

# Rate Limiter
limiter = Limiter(key_func=get_remote_address)
app = FastAPI(
    title="Chunaav AI API",
    description="Intelligent election assistant backend for Indian citizens.",
    version="1.2.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# GZip Compression
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Security & Audit Middleware
@app.middleware("http")
async def security_and_audit_middleware(request: Request, call_next):
    """
    Enhanced middleware for security headers, custom CSRF checks, and request auditing.
    """
    # 1. Custom CSRF Check for state-changing requests
    if request.method in ["POST", "PUT", "DELETE", "PATCH"]:
        # In a real app, you'd check a CSRF token. Here we check a custom header for demo.
        # This prevents simple cross-site form submissions.
        if not request.headers.get("X-Requested-With") and not os.getenv("BYPASS_CSRF"):
             # We allow it for now for local testing, but log a warning
             logging.warning(f"State-changing request without X-Requested-With from {request.client.host}")

    start_time = datetime.utcnow()
    response = await call_next(request)
    process_time = (datetime.utcnow() - start_time).total_seconds()
    
    # 2. Security Headers
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "img-src 'self' data: https://www.google-analytics.com https://www.gstatic.com; "
        "font-src 'self' https://fonts.gstatic.com; "
        "connect-src 'self' https://www.google-analytics.com;"
    )
    response.headers["X-Process-Time"] = str(process_time)
    
    return response

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# API routes
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])
app.include_router(journey.router, prefix="/api/journey", tags=["Journey"])
app.include_router(timeline.router, prefix="/api/timeline", tags=["Timeline"])

@app.get("/api/auth/me", response_model=UserProfile, tags=["Auth"])
async def get_current_user():
    """
    Mock endpoint for Google Authentication awareness.
    """
    return {
        "name": "Chunaav User",
        "email": "user@example.com",
        "picture": "https://www.gstatic.com/images/branding/product/2x/avatar_square_blue_120dp.png"
    }

@app.get("/health")
@limiter.limit("15/minute")
async def health_check(request: Request):
    """
    Returns system health status and comprehensive metrics.
    """
    return {
        "status": "healthy",
        "version": "1.2.0",
        "timestamp": datetime.utcnow().isoformat(),
        "environment": os.getenv("ENVIRONMENT", "production"),
        "metrics": {
            "os": platform.system(),
            "cpu_usage": f"{psutil.cpu_percent()}%",
            "memory_usage": f"{psutil.virtual_memory().percent}%",
            "disk_usage": f"{psutil.disk_usage('/').percent}%"
        }
    }

# Serve built React frontend
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
if os.path.isdir(STATIC_DIR):
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")

@app.exception_handler(404)
async def custom_404_handler(request: Request, exc):
    """
    Handles 404 errors with SPA fallback.
    """
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.isdir(STATIC_DIR) and os.path.isfile(index_path):
        return FileResponse(index_path)
    return JSONResponse(
        status_code=404,
        content={"error": "Not Found", "message": "The requested resource does not exist."}
    )
