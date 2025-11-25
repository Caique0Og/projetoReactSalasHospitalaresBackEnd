# Integrantes:

Caique Rodrigues Diniz RA: 2401700
Kauan Pedrosa Marques Da Silva RA: 2401743
Rafael Lima Reis RA: 2401699

# Room Rental API (Flask MVC)

Projeto exemplo em Flask seguindo arquitetura MVC para gerenciar clientes e quartos, com endpoints para alugar/quitar/consultar.

## Estrutura
```
room_rental_api/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── controllers.py
│   ├── services.py
│   └── database.py
├── migrations/ (opcional)
├── requirements.txt
├── run.py
├── Dockerfile
└── README.md
```

## Como rodar localmente (sem Docker)
1. Crie um virtualenv:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode a aplicação:
   ```bash
   export FLASK_APP=run.py
   export FLASK_ENV=development
   flask run
   ```
   ou
   ```bash
   python run.py
   ```
4. A documentação Swagger estará disponível em: `http://127.0.0.1:5000/`

## Como rodar com Docker
1. Build da imagem:
   ```bash
   docker build -t room_rental_api .
   ```
2. Rodar container:
   ```bash
   docker run -p 5000:5000 room_rental_api
   ```
3. Acesse `http://localhost:5000/`

## Endpoints principais (Swagger)
- `/clientes` (GET, POST)
- `/clientes/<id>` (GET, PUT, DELETE)
- `/quartos` (GET, POST)
- `/quartos/<id>` (GET, PUT, DELETE)
- `/aluguel` (POST) - alugar quarto para cliente
- `/pagamento` (POST) - simular pagamento

## Notas
- Banco: SQLite por padrão (`data.sqlite`).
- Projeto simples para fins educacionais; em produção, trocar DB, adicionar autenticação, validações e testes.
