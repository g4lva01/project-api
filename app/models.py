from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from .database import Base

class Borrower(Base):
    __tablename__ = "borrowers"
    id = Column(Integer, primary_key=True, index=True)
    nmSujeito = Column(String, unique=True, index=True)
    Regiao = Column(String)
    nmUnidadeFederal = Column(String)
    nmAbrangenciaNacional = Column(String)
    projects = relationship("Project", back_populates="borrower")

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    cdCartaConsulta = Column(String, unique=True, index=True)
    nmProjeto = Column(String)
    sgProjeto = Column(String)
    nmSetor = Column(String)
    deFase = Column(String)
    dtRecebimento = Column(String)
    borrower_id = Column(Integer, ForeignKey("borrowers.id"))
    borrower = relationship("Borrower", back_populates="projects")
    fundings = relationship("Funding", back_populates="project")

class Funding(Base):
    __tablename__ = "fundings"
    id = Column(Integer, primary_key=True, index=True)
    TipoFinanciamento = Column(String)
    sgFonte = Column(String)
    VlDolar = Column(Float)
    CpVlDolar = Column(Float)
    sgMoeda = Column(String)
    dtValidadeRecomendacao = Column(String)
    dtReuniaoNegociacao = Column(String)
    dtAprovDiretoria = Column(String)
    dtAprovacaoSenado = Column(String)
    nuResolucaoSenado = Column(String)
    dtAssinatura = Column(String)
    nuoperacao = Column(String)
    dtPrimeiraAmortizacao = Column(String)
    dtUltimaAmortizacao = Column(String)
    dtUltimoDesembolsoOriginal = Column(String)
    dtUltimoDesembolsoVigente = Column(String)
    project_id = Column(Integer, ForeignKey("projects.id"))
    project = relationship("Project", back_populates="fundings")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String)  # 'admin' ou 'reader'