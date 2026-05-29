# Sistema de Triagem Hematológica — Item 04 (Testes)

Reimplementação do projeto [Selecao-FESF-SUS](https://github.com/beaxmorais/Selecao-FESF-SUS), com foco na comprovação do **Item 04 – BAREMA**: testes unitários e de integração com Pytest.

**Stack:** FastAPI + SQLAlchemy + PostgreSQL + Pytest | Next.js + Zustand + Tailwind

## Requisitos atendidos (Item 04)

- **Testes unitários** com Pytest (segurança, prioridade, transições de status, CRUD)
- **Testes de integração** com Pytest + FastAPI TestClient (auth, pacientes, encaminhamentos, dashboard, usuários)
- Marcadores `-m unit` e `-m integration` em `pytest.ini`
- Fixtures reutilizáveis com SQLite em memória (`conftest.py`)
- Dependências declaradas em `requirements.txt` (`pytest`, `httpx`)
- Instruções completas de execução

**Total:** 38 testes automatizados.

## Estrutura da suíte

```
backend/tests/
├── conftest.py              # Fixtures: DB, usuários, tokens
├── unit/
│   ├── test_security.py     # JWT e hash de senha
│   ├── test_priority.py     # Cálculo de prioridade clínica
│   ├── test_referrals_service.py  # Transições de status
│   └── test_patient_crud.py # CRUD de pacientes
└── integration/
    ├── test_auth.py         # Login OAuth2 e /me
    ├── test_patients.py     # API de pacientes
    ├── test_referrals.py    # Fluxo de encaminhamentos
    ├── test_reports.py      # Dashboard
    └── test_users.py        # Gestão de usuários
```

## Cobertura por tipo


| Tipo           | O que testa                                                          |
| -------------- | -------------------------------------------------------------------- |
| **Unitários**  | Regras de negócio isoladas (prioridade, segurança, transições, CRUD) |
| **Integração** | Fluxos completos via HTTP (auth, CRUD, encaminhamentos, dashboard)   |


## Como executar os testes

### Pré-requisitos

- Python 3.12+

### Suíte completa

```bash
cd backend
pip install -r requirements.txt
pytest
```

### Apenas unitários

```bash
pytest -m unit
```

### Apenas integração

```bash
pytest -m integration
```

### Com detalhes

```bash
pytest -v
```

## Como rodar o sistema (opcional)

Para validar manualmente além dos testes:

```bash
cp .env.example .env
docker compose up --build -d
docker compose exec backend alembic upgrade head
docker compose exec backend python -m app.seed
```

- **Frontend:** [http://localhost:3000](http://localhost:3000)
- **Swagger:** [http://localhost:8000/docs](http://localhost:8000/docs)

### Credenciais de demonstração


| Perfil      | E-mail                                                    | Senha      |
| ----------- | --------------------------------------------------------- | ---------- |
| Admin       | [admin@example.com](mailto:admin@example.com)             | admin123   |
| Solicitante | [solicitante@example.com](mailto:solicitante@example.com) | solicit123 |
| Regulador   | [regulador@example.com](mailto:regulador@example.com)     | regul123   |


## Checklist de validação

- `pytest` executa 38 testes sem falhas
- `pytest -m unit` roda apenas testes unitários
- `pytest -m integration` roda apenas testes de integração
- Testes cobrem autenticação OAuth2/JWT e fluxos de negócio

## Relação com os demais repositórios


| Repositório                                                                    | Foco                 |
| ------------------------------------------------------------------------------ | -------------------- |
| [Selecao-FESF-SUS-1-F.C](https://github.com/beaxmorais/Selecao-FESF-SUS-1-F.C) | Stack fullstack base |
| [Selecao-FESF-SUS-2-F.C](https://github.com/beaxmorais/Selecao-FESF-SUS-2-F.C) | Docker + OAuth2      |
| [Selecao-FESF-SUS-3-F.C](https://github.com/beaxmorais/Selecao-FESF-SUS-3-F.C) | Redis/cache          |
| **Este (Item 04)**                                                             | Testes Pytest        |
| [Selecao-FESF-SUS](https://github.com/beaxmorais/Selecao-FESF-SUS)             | Sistema completo     |


