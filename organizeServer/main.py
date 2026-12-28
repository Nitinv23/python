import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from database.connection import MongoDb
from routers import user_router,auth_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await MongoDb.connect()
    app.state.db = MongoDb.database

    yield

    # Shutdown
    await MongoDb.close()


app = FastAPI(
    title="FastAPI Learning Project",
    lifespan=lifespan
)


# Register routers
app.include_router(user_router.router)
app.include_router(auth_router.router)


# Request timing middleware
@app.middleware("http")
async def log_request_time(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    duration = time.perf_counter() - start_time

    print(
        f"{request.method} {request.url.path} "
        f"completed in {duration:.4f} seconds"
    )

    return response


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)