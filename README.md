# FastAPI Supabase Authentication API

A secure authentication API built with FastAPI and Supabase Auth.

The project implements user signup, login, logout, JWT verification,
protected routes, reusable FastAPI authentication dependencies, and
Swagger UI Bearer authentication.

## Features

- User signup with Supabase Auth
- User login with access and refresh tokens
- JWT verification through Supabase
- Protected profile endpoint
- Protected dashboard endpoint
- Protected logout endpoint
- Reusable FastAPI authentication dependency
- Swagger UI Bearer authentication
- Environment-based configuration

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Supabase Auth
- Supabase Python SDK
- Pydantic
- python-dotenv
- uv

## Environment Variables

Create a `.env` file in the project root:

```env
SUPABASE_URL=your_project_url
SUPABASE_KEY=your_publishable_key
PORT=8000


---

## Installation

Because you are using `uv`:

```markdown
## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-auth.git
cd fastapi-auth


---

# Part J — Run command

Your Windows machine had the Application Control problem with `uvicorn.exe`, so document the command that actually works for you:

```markdown
## Running the Application

Start the development server:

```bash
uv run python -m uvicorn fastapi_auth.main:app --reload


The PDF requires a documented single command for running the server. :contentReference[oaicite:4]{index=4}

---

# Part K — API Reference

Use this table:

```markdown
## API Reference

| Method | Endpoint | Authentication | Description |
|---|---|---|---|
| POST | `/auth/signup` | No | Create a new user account |
| POST | `/auth/login` | No | Authenticate and return tokens |
| POST | `/auth/logout` | Bearer token | Log out the authenticated user |
| GET | `/public/info` | No | Return public information |
| GET | `/protected/profile` | Bearer token | Return authenticated user information |
| GET | `/protected/dashboard` | Bearer token | Access the protected dashboard |

## Authentication Flow

1. A user signs up through `/auth/signup`.
2. Supabase Auth creates the user.
3. The user logs in through `/auth/login`.
4. Supabase returns an access token and refresh token.
5. The client sends the access token using:

   `Authorization: Bearer <token>`

6. FastAPI's authentication dependency extracts the token.
7. Supabase verifies the token.
8. If valid, the authenticated user is injected into the protected route.
9. Invalid or expired tokens return `401 Unauthorized`.

## Swagger Documentation

FastAPI provides interactive Swagger documentation at:

`http://localhost:8000/docs`

Protected endpoints use FastAPI's HTTP Bearer security scheme.

To test a protected endpoint:

1. Login using `/auth/login`.
2. Copy the returned `access_token`.
3. Click **Authorize** in Swagger.
4. Enter the access token.
5. Execute `/protected/profile` or `/protected/dashboard`.

## Swagger Documentation

FastAPI provides interactive Swagger documentation at:

`http://localhost:8000/docs`

Protected endpoints use FastAPI's HTTP Bearer security scheme.

To test a protected endpoint:

1. Login using `/auth/login`.
2. Copy the returned `access_token`.
3. Click **Authorize** in Swagger.
4. Enter the access token.
5. Execute `/protected/profile` or `/protected/dashboard`.

### Swagger UI

![Swagger UI](docs/swagger.png)

## Testing

The following cases were verified:

- Signup with valid credentials → `201`
- Signup with missing fields → `400`
- Login with valid credentials → `200`
- Login with invalid credentials → `401`
- Protected route without token → `401`
- Protected route with invalid token → `401`
- Protected route with tampered token → `401`
- Protected route with valid token → `200`
- Logout with valid token → `204`
- Public endpoint without authentication → `200`

## Security Notes

- Supabase manages password storage and hashing.
- Passwords are not stored by this application.
- Supabase credentials are loaded through environment variables.
- The `.env` file is excluded from Git.
- The Supabase secret/service-role key is never used.
- Protected routes verify access tokens through Supabase Auth.