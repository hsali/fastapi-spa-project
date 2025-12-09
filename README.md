# FastAPI + SPA Example

Simple FastAPI microservice that serves a single-page application (plain JavaScript) and provides register/login/hello endpoints you can test with Postman.

Quick start (PowerShell):

```powershell
cd d:\fastapi-spa-project
python -m venv .venv; .\.venv\Scripts\Activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- Open the SPA at: `http://127.0.0.1:8000/` (served from the app)
- Test endpoints with Postman:
  - `POST http://127.0.0.1:8000/register` (JSON body: `{ "username":"bob", "email":"bob@example.com", "password":"secret" }`)
  - `POST http://127.0.0.1:8000/login` (JSON body: `{ "username":"bob", "password":"secret" }`)
  - `GET http://127.0.0.1:8000/hello` with header `Authorization: Bearer <token>`

Notes:
- This project uses an SQLite DB `users.db` stored in the project root for simplicity.
- The JWT secret is embedded for demo purposes; change it for production and store it securely.
