from fastapi import APIRouter, Header, HTTPException
from fastapi_auth.supabase_client import supabase

router = APIRouter(
    prefix="/protected",
    tags=["Protected"],
)


@router.get("/profile")
def profile(authorization: str | None = Header(default=None)):

    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Access token required",
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Access token required",
        )

    token = authorization.removeprefix("Bearer ").strip()

    try:
        response = supabase.auth.get_user(token)

        if not response.user:
            raise HTTPException(
                status_code=401,
                detail="Invalid or expired token",
            )

        return {
            "id": response.user.id,
            "email": response.user.email,
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
        )