## 👥 Integrantes do Grupo

- **Charles Pereira Marcelino Júnior** — RGM: 29988896  
- **Gabriel Galvão Soares Silva** — RGM: 30341361  
- **Henrique Gonçalves** — RGM: 29131774  
- **João Pedro Correia** — RGM: 35885513  
- **Willk Pedreira Contiero** — RGM: 29371511

## Implementação de API Backend para Dados de Projetos

Abaixo está a implementação completa da API backend com base nos requisitos fornecidos. Analisei os dados da planilha "Dados" e "Dicionário". Os dados representam projetos com detalhes de financiamento de várias fontes. Para atender ao requisito de pelo menos 3 entidades relacionadas:

- *Mutuário (Borrower)*: Representa o mutuário (nmSujeito), com atributos Regiao, nmUnidadeFederal, nmAbrangenciaNacional. Único por nmSujeito.
- *Projeto (Project)*: Representa a carta-consulta (cdCartaConsulta), com atributos nmProjeto, sgProjeto, nmSetor, deFase, dtRecebimento. Possui relação 1:N com Mutuário (um mutuário tem muitos projetos) e Financiamento.
- *Financiamento (Funding)*: Representa os detalhes de financiamento de um projeto, com atributos TipoFinanciamento, sgFonte, VlDolar, CpVlDolar, sgMoeda e todas as datas/números. Possui relação 1:N com Projeto (um projeto pode ter vários financiamentos de diferentes fontes).

Isso captura as relações observadas nos dados (por exemplo, mesmo projeto com múltiplos sgFonte).

A API utiliza FastAPI para endpoints RESTful, SQLAlchemy para ORM com SQLite, JWT para autenticação (com tokens de acesso e refresh), autorização baseada em papéis (admin para CRUD, leitor para leitura). Paginação, ordenação e filtros dinâmicos estão incluídos para pontos extras. Um script load_data.py analisa os dados (lidando com vírgulas em campos) e carrega no banco a partir do texto (ou CSV/JSON se convertido).

### Instruções de Instalação (de README.md)
1. Clone o repositório: git clone <url-do-repositório>
2. Crie um ambiente virtual: python -m venv venv; source venv/bin/activate (Unix) ou venv\Scripts\activate (Windows)
3. Instale dependências: pip install fastapi uvicorn sqlalchemy pydantic pyjwt passlib[bcrypt] python-jose[cryptography] pandas
4. Execute o script de carga: python load_data.py (popula o banco com dados)
5. Inicie o servidor: uvicorn app.main:app --reload
6. Acesse a documentação Swagger em http://127.0.0.1:8000/docs
7. Crie usuários via endpoint /users/ (somente admin, o admin inicial pode ser adicionado via load_data.py)

Para Git Flow: Use git flow init, crie branches de feature para mudanças, release para versões.

### Estrutura do Código
Estrutura do repositório:

```text
project-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── deps.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── borrowers.py
│   │   ├── projects.py
│   │   └── fundings.py
├── load_data.py
├── test.db (gerado)
└── README.md
