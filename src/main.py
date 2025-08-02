from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import structlog

from src.config import settings
from src.routes import health, chat, mcp
from src.services.gemini import gemini_service
from src.services.tool_executor import tool_executor

logger = structlog.get_logger()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle."""
    logger.info("Starting PyAirtable AI Service")
    
    # Initialize services
    await gemini_service.initialize()
    await tool_executor.initialize()
    
    yield
    
    # Cleanup
    logger.info("Shutting down PyAirtable AI Service")

app = FastAPI(
    title="PyAirtable AI Service",
    description="Combined LLM Orchestrator and MCP Server",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["health"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(mcp.router, prefix="/mcp", tags=["mcp"])

@app.get("/")
async def root():
    return {
        "service": "PyAirtable AI Service",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "chat": "/chat",
            "mcp": "/mcp"
        }
    }
