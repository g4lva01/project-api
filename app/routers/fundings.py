from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app import crud, models, schemas
from app.database import get_db
from app.deps import get_current_active_user, get_current_active_admin

router = APIRouter()

# 🔍 Listar financiamentos com paginação e filtro
@router.get("/", response_model=List[schemas.Funding])
def read_fundings(
    skip: int = 0,
    limit: int = 10,
    project_id: Optional[int] = Query(None, description="Filtrar por ID do projeto"),
    tipo: Optional[str] = Query(None, description="Filtrar por tipo de financiamento"),
    fonte: Optional[str] = Query(None, description="Filtrar por sigla da fonte"),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
):
    return crud.get_fundings(db=db, skip=skip, limit=limit, project_id=project_id, tipo=tipo, fonte=fonte)

# ➕ Criar financiamento (admin)
@router.post("/", response_model=schemas.Funding)
def create_funding(
    funding: schemas.FundingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_admin),
):
    return crud.create_funding(db=db, funding=funding)

# 🔎 Obter financiamento específico
@router.get("/{funding_id}", response_model=schemas.Funding)
def read_funding(
    funding_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user),
):
    db_funding = crud.get_funding(db=db, funding_id=funding_id)
    if not db_funding:
        raise HTTPException(status_code=404, detail="Financiamento não encontrado")
    return db_funding

# ✏️ Atualizar financiamento (admin)
@router.put("/{funding_id}", response_model=schemas.Funding)
def update_funding(
    funding_id: int,
    funding: schemas.FundingUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_admin),
):
    return crud.update_funding(db=db, funding_id=funding_id, funding=funding)

# ❌ Deletar financiamento (admin)
@router.delete("/{funding_id}")
def delete_funding(
    funding_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_admin),
):
    crud.delete_funding(db=db, funding_id=funding_id)
    return {"detail": "Financiamento deletado com sucesso"}