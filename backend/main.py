from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import (
    auth_router,
    ator_router,
    demanda_router,
    expertise_router,
    matchmaking_router
)

app = FastAPI(
    title="API Matchmaking Tríplice Hélice",
    description="Módulo de corretagem digital de inovação para gestão municipal.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)
app.include_router(ator_router.router)
app.include_router(demanda_router.router)
app.include_router(expertise_router.router)
app.include_router(matchmaking_router.router)