from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_borrower(db: Session, borrower_id: int):
    return db.query(models.Borrower).filter(models.Borrower.id == borrower_id).first()

def get_borrowers(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Borrower).offset(skip).limit(limit).all()

def create_borrower(db: Session, borrower: schemas.BorrowerCreate):
    db_borrower = models.Borrower(**borrower.dict())
    db.add(db_borrower)
    db.commit()
    db.refresh(db_borrower)
    return db_borrower

# Funções semelhantes para update, delete de borrower

def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()

def get_projects(db: Session, skip: int = 0, limit: int = 10, q: str = None):
    query = db.query(models.Project)
    if q:
        query = query.filter(models.Project.nmProjeto.ilike(f"%{q}%"))
    return query.offset(skip).limit(limit).all()

def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = models.Project(**project.dict())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

# Semelhante para funding

def get_funding(db: Session, funding_id: int):
    return db.query(models.Funding).filter(models.Funding.id == funding_id).first()

def get_fundings(db: Session, skip: int = 0, limit: int = 10, q: str = None):
    query = db.query(models.Funding)
    if q:
        query = query.filter(models.Funding.sgFonte.ilike(f"%{q}%"))
    return query.offset(skip).limit(limit).all()

def create_funding(db: Session, funding: schemas.FundingCreate):
    db_funding = models.Funding(**funding.dict())
    db.add(db_funding)
    db.commit()
    db.refresh(db_funding)
    return db_funding

# CRUD de usuário
def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(username=user.username, hashed_password=hashed_password, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_borrower(db: Session, borrower_id: int, borrower: schemas.BorrowerUpdate):
    db_borrower = get_borrower(db, borrower_id)
    if not db_borrower:
        return None
    for key, value in borrower.dict(exclude_unset=True).items():
        setattr(db_borrower, key, value)
    db.commit()
    db.refresh(db_borrower)
    return db_borrower

def delete_borrower(db: Session, borrower_id: int):
    db_borrower = get_borrower(db, borrower_id)
    if not db_borrower:
        return None
    db.delete(db_borrower)
    db.commit()
    return db_borrower
