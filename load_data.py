import re
from sqlalchemy.orm import sessionmaker
from app.database import engine
from app.models import Base, Borrower, Project, Funding
from app.crud import create_user
from app.schemas import UserCreate

Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()

# Texto dos dados (inserir o conteúdo completo do <DOCUMENT> aqui; truncado na consulta)
data_text = """<inserir dados completos aqui>"""

# Parse da planilha Dados
rows = re.findall(r'row\d+: (.*)', data_text.split('<SHEET id="0" name="Dados">')[1].split('</SHEET>')[0])

headers = rows[0].split(',')

borrower_cache = {}
project_cache = {}

for row_line in rows[1:]:
    fields = row_line.split(',')
    rev_fields = list(reversed(fields))
    last_21 = list(reversed(rev_fields[0:21]))
    first_5_rev = rev_fields[21:]
    first_5 = list(reversed(first_5_rev))
    while len(first_5) > 5:
        first_5[1] += ',' + first_5[2]
        del first_5[2]
    parsed = first_5 + last_21
    
    if len(parsed) != 26:
        continue
    
    cdCartaConsulta = parsed[0].strip()
    nmProjeto = parsed[1].strip()
    sgProjeto = parsed[2].strip()
    nmSetor = parsed[3].strip()
    nmSujeito = parsed[4].strip()
    Regiao = parsed[5].strip()
    nmUnidadeFederal = parsed[6].strip()
    nmAbrangenciaNacional = parsed[7].strip()
    TipoFinanciamento = parsed[8].strip()
    sgFonte = parsed[9].strip()
    VlDolar = float(parsed[10].strip() or 0)
    CpVlDolar = float(parsed[11].strip() or 0)
    sgMoeda = parsed[12].strip()
    deFase = parsed[13].strip()
    dtRecebimento = parsed[14].strip()
    dtValidadeRecomendacao = parsed[15].strip()
    dtReuniaoNegociacao = parsed[16].strip()
    dtAprovDiretoria = parsed[17].strip()
    dtAprovacaoSenado = parsed[18].strip()
    nuResolucaoSenado = parsed[19].strip()
    dtAssinatura = parsed[20].strip()
    nuoperacao = parsed[21].strip()
    dtPrimeiraAmortizacao = parsed[22].strip()
    dtUltimaAmortizacao = parsed[23].strip()
    dtUltimoDesembolsoOriginal = parsed[24].strip()
    dtUltimoDesembolsoVigente = parsed[25].strip()
    
    # Criar/buscar mutuário
    if nmSujeito not in borrower_cache:
        borrower = Borrower(nmSujeito=nmSujeito, Regiao=Regiao, nmUnidadeFederal=nmUnidadeFederal, nmAbrangenciaNacional=nmAbrangenciaNacional)
        session.add(borrower)
        session.flush()
        borrower_cache[nmSujeito] = borrower.id
    borrower_id = borrower_cache[nmSujeito]
    
    # Criar/buscar projeto
    if cdCartaConsulta not in project_cache:
        project = Project(cdCartaConsulta=cdCartaConsulta, nmProjeto=nmProjeto, sgProjeto=sgProjeto, nmSetor=nmSetor, deFase=deFase, dtRecebimento=dtRecebimento, borrower_id=borrower_id)
        session.add(project)
        session.flush()
        project_cache[cdCartaConsulta] = project.id
    project_id = project_cache[cdCartaConsulta]
    
    # Criar financiamento
    funding = Funding(project_id=project_id, TipoFinanciamento=TipoFinanciamento, sgFonte=sgFonte, VlDolar=VlDolar, CpVlDolar=CpVlDolar, sgMoeda=sgMoeda,
                      dtValidadeRecomendacao=dtValidadeRecomendacao, dtReuniaoNegociacao=dtReuniaoNegociacao, dtAprovDiretoria=dtAprovDiretoria,
                      dtAprovacaoSenado=dtAprovacaoSenado, nuResolucaoSenado=nuResolucaoSenado, dtAssinatura=dtAssinatura, nuoperacao=nuoperacao,
                      dtPrimeiraAmortizacao=dtPrimeiraAmortizacao, dtUltimaAmortizacao=dtUltimaAmortizacao, dtUltimoDesembolsoOriginal=dtUltimoDesembolsoOriginal,
                      dtUltimoDesembolsoVigente=dtUltimoDesembolsoVigente)
    session.add(funding)

session.commit()

# Adicionar usuários iniciais
admin = UserCreate(username="admin", password="adminpass", role="admin")
reader = UserCreate(username="reader", password="readerpass", role="reader")
create_user(session, admin)
create_user(session, reader)

print("Dados carregados!")