from pydantic import BaseModel
from typing import List, Optional

class BorrowerBase(BaseModel):
    nmSujeito: str
    Regiao: str
    nmUnidadeFederal: str
    nmAbrangenciaNacional: str

class BorrowerCreate(BorrowerBase):
    pass

class Borrower(BorrowerBase):
    id: int
    class Config:
        from_attributes = True

class ProjectBase(BaseModel):
    cdCartaConsulta: str
    nmProjeto: str
    sgProjeto: str
    nmSetor: str
    deFase: str
    dtRecebimento: str

class ProjectCreate(ProjectBase):
    borrower_id: int

class Project(ProjectBase):
    id: int
    borrower_id: int
    class Config:
        from_attributes = True

class FundingBase(BaseModel):
    TipoFinanciamento: str
    sgFonte: str
    VlDolar: float
    CpVlDolar: float
    sgMoeda: str
    dtValidadeRecomendacao: str
    dtReuniaoNegociacao: str
    dtAprovDiretoria: str
    dtAprovacaoSenado: str
    nuResolucaoSenado: str
    dtAssinatura: str
    nuoperacao: str
    dtPrimeiraAmortizacao: str
    dtUltimaAmortizacao: str
    dtUltimoDesembolsoOriginal: str
    dtUltimoDesembolsoVigente: str

class FundingCreate(FundingBase):
    project_id: int

class Funding(FundingBase):
    id: int
    project_id: int
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str
    role: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class BorrowerUpdate(BaseModel):
    nmSujeito: Optional[str] = None
    Regiao: Optional[str] = None
    nmUnidadeFederal: Optional[str] = None
    nmAbrangenciaNacional: Optional[str] = None

class ProjectUpdate(BaseModel):
    cdCartaConsulta: Optional[str] = None
    nmProjeto: Optional[str] = None
    sgProjeto: Optional[str] = None
    nmSetor: Optional[str] = None
    deFase: Optional[str] = None
    dtRecebimento: Optional[str] = None
    borrower_id: Optional[int] = None

class FundingUpdate(BaseModel):
    TipoFinanciamento: Optional[str] = None
    sgFonte: Optional[str] = None
    VlDolar: Optional[float] = None
    CpVlDolar: Optional[float] = None
    sgMoeda: Optional[str] = None
    dtValidadeRecomendacao: Optional[str] = None
    dtReuniaoNegociacao: Optional[str] = None
    dtAprovDiretoria: Optional[str] = None
    dtAprovacaoSenado: Optional[str] = None
    nuResolucaoSenado: Optional[str] = None
    dtAssinatura: Optional[str] = None
    nuoperacao: Optional[str] = None
    dtPrimeiraAmortizacao: Optional[str] = None
    dtUltimaAmortizacao: Optional[str] = None
    dtUltimoDesembolsoOriginal: Optional[str] = None
    dtUltimoDesembolsoVigente: Optional[str] = None
    project_id: Optional[int] = None
