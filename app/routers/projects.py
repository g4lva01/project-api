from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app import crud, models, schemas
from app.database import get_db
from app.deps import get_current_user, get_current_active_admin, get_current_active_user

router = APIRouter()

# 🔒 Apenas usuários autenticados podem listar projetos
@router.get("/", response_model=List[schemas.Project])
def read_projects(
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = Query(None, description="Buscar por nome ou sigla"),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
):
    return crud.get_projects(db=db, skip=skip, limit=limit, search=search)

# 🔒 Apenas admin pode criar projeto
@router.post("/", response_model=schemas.Project)
def create_project(
    project: schemas.ProjectCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_admin),
):
    return crud.create_project(db=db, project=project)

# 🔒 Apenas usuários autenticados podem ver projeto específico
@router.get("/{project_id}", response_model=schemas.Project)
def read_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
):
    db_project = crud.get_project(db=db, project_id=project_id)
    if not db_project:
        raise HTTPException(status_code=404, detail="Projeto não encontrado")
    return db_project

# 🔒 Apenas admin pode atualizar
@router.put("/{project_id}", response_model=schemas.Project)
def update_project(
    project_id: int,
    project: schemas.ProjectUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_admin),
):
    return crud.update_project(db=db, project_id=project_id, project=project)

# 🔒 Apenas admin pode deletar
@router.delete("/{project_id}")
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_admin),
):
    crud.delete_project(db=db, project_id=project_id)
    return {"detail": "Projeto deletado com sucesso"}