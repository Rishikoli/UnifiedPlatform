from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import all routers
from app.api import chat, voice, investigations, analytics, tribunal, reports

app = FastAPI(
    title="UnifiedPlatform API",
    description="Backend API for AdversaryIQ and SentryFIR running on Zoho Catalyst AppSail",
    version="1.0.0"
)

# CORS Middleware for the Catalyst Slate frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this to the Slate domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(chat.router, prefix="/api/v1/chat", tags=["Conversational Intelligence"])
app.include_router(voice.router, prefix="/api/v1/voice", tags=["Zia Voice Integration"])
app.include_router(investigations.router, prefix="/api/v1/investigations", tags=["Case & Threat Investigations"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["Crime & Threat Analytics"])
app.include_router(tribunal.router, prefix="/api/v1/tribunal", tags=["Human-in-the-Loop Tribunal"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["SmartBrowz PDF Reports"])

@app.get("/health")
async def health_check():
    """Basic health check endpoint for AppSail container monitoring."""
    return {"status": "ok", "platform": "UnifiedPlatform"}
