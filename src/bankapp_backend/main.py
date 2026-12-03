from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy.orm import configure_mappers
from starlette.middleware.cors import CORSMiddleware

from .db import init_db
from .routers import borrowers, loans, transactions, users

# Load all mapped classes before SQLAlchemy resolves string-based relationships.
configure_mappers()


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(borrowers.router, prefix="/api/v1")
app.include_router(loans.router, prefix="/api/v1")
app.include_router(transactions.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
