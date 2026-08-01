import logging
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .routers import ai_search, favorites, properties
from .seed import seed

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("homematch")


@asynccontextmanager
async def lifespan(app: FastAPI):
    seed()  # no-op if the DB is already populated
    yield


app = FastAPI(
    title="HomeMatch AI API",
    description="REST API powering the HomeMatch AI real-estate recommendation app.",
    version="1.0.0",
    lifespan=lifespan,
)

_default_origins = "http://localhost:3000,http://127.0.0.1:3000"
origins = [o.strip() for o in (os.getenv("FRONTEND_ORIGINS") or _default_origins).split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error."},
    )


@app.get("/api/health", tags=["health"])
def health_check():
    return {"status": "ok"}


app.include_router(properties.router)
app.include_router(favorites.router)
app.include_router(ai_search.router)
