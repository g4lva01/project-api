from fastapi import APIRouter
from .auth import router as auth_router
from .borrowers import router as borrowers_router
from .projects import router as projects_router
from .fundings import router as fundings_router

api_router = APIRouter()
api_router.include_router(auth_router, prefix="/auth", tags=["Auth"])
api_router.include_router(borrowers_router, prefix="/borrowers", tags=["Borrowers"])
api_router.include_router(projects_router, prefix="/projects", tags=["Projects"])
api_router.include_router(fundings_router, prefix="/fundings", tags=["Fundings"])