# Health Steps API 

API desenvolvida em **Flask** para gerenciar usuários, passos, metas e streaks de um aplicativo de contagem de passos integrado ao **Expo (React Native)**.

---

## Tecnologias
- Python 3.13
- Flask 3.0
- PostgreSQL (pg8000)
- Dotenv para variáveis de ambiente
- Estrutura RESTful



## Estrutura

project/
│
├── app/
│   ├── __init__.py        # Cria a instância do Flask e registra rotas
│   ├── routes.py          # Endpoints da API (CRUD de usuários, etc.)
│   ├── db.py              # Conexão com o banco de dados
│   ├── config.py          # Configurações (variáveis de ambiente)
│   └── models.py          # (Opcional) Definições de tabelas/ORM se usar SQLAlchemy
│
├── requirements.txt       # Dependências (Flask, psycopg2, etc.)
├── run.py                 # Ponto de entrada da aplicação
└── README.md              # Documentação do projeto
