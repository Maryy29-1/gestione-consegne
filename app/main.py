from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .routers import ordini, corrieri, mezzi, webhook
from .database import Base, engine
import os
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Sistema Gestione Consegne")

# Abilita CORS -->per permettere ai siti web di fare richieste al server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(ordini.router)
app.include_router(corrieri.router)
app.include_router(mezzi.router, prefix="/mezzi")
app.include_router(webhook.router)

current_dir = os.path.dirname(os.path.abspath(__file__))
frontend_dir = os.path.join(current_dir, "..", "frontend")

app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="static")
