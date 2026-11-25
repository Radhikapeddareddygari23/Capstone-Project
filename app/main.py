"""
Main FastAPI application entrypoint.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes import health, menu, orders


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    print(f"[*] Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    print(f"[*] Story Anchor: {settings.STORY_ANCHOR} (Week 1 Capstone)")
    print(f"[*] Environment: {settings.ENVIRONMENT} | Listening on {settings.HOST}:{settings.PORT}")
    yield
    # Graceful shutdown logic
    print("[*] Gracefully draining active connections. Goodbye!")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Week 1 Capstone Project: Production Restaurant Order Processing API deployed on Kubernetes and AWS.",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware for demo client connectivity
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register route modules
app.include_router(health.router)
app.include_router(menu.router)
app.include_router(orders.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Bistro Opening Night API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "health": "/healthz",
        "story_anchor": settings.STORY_ANCHOR
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=settings.DEBUG)
