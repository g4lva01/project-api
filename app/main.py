from fastapi import FastAPI
from .database import engine
from .models import Base
from .routers import auth, borrowers, projects, fundings

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(borrowers.router)
app.include_router(projects.router)  # Semelhante para fundings

from app.routers import api_router
app.include_router(api_router)