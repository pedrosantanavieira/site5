# User Management REST API (Flask + SQLite)

Uma API RESTful simples e eficiente para gerenciamento de usuários, construída com Python, Flask e SQLite. O projeto foca em boas práticas de back-end, como validação de dados e tratamento de erros de banco de dados.

## 🚀 Tecnologias Utilizadas
- **Python 3**
- **Flask**
- **SQLite3**

## 🎯 Funcionalidades e Rotas
- `GET /users`: Retorna a lista de todos os usuários cadastrados (Status 200).
- `POST /users`: Cria um novo usuário (Requer envio de JSON com `name` e `email`).
  - Retorna Status 201 (Created) em caso de sucesso.
  - Retorna Status 400 (Bad Request) se faltarem campos obrigatórios.
  - Retorna Status 400 se o e-mail já estiver cadastrado (validação via `IntegrityError`).

## ⚙️ Como rodar o projeto localmente
1. Clone o repositório.
2. Instale o Flask: `pip install Flask`
3. Execute a aplicação: `python app.py`
4. A API estará disponível em `http://localhost:5000`

## 🧠 Aprendizados
Desenvolvimento de APIs REST com Flask, manipulação de banco de dados SQLite via Python, uso de consultas parametrizadas para segurança (evitar SQL Injection) e tratamento de exceções (`try/except`) para garantir a integridade dos dados.
