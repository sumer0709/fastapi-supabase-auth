from fastapi import Header, HTTPException

from fastapi_auth.supabase_client import supabase


def get_current_user(
    authorization: str | None = Header(default=None),
):
    # 1. Check Authorization header
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Access token required",
        )

    # 2. Check Bearer scheme
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Access token required",
        )

    # 3. Extract token
    token = authorization.removeprefix("Bearer ").strip()

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Access token required",
        )

    # 4. Verify token with Supabase
    try:
        response = supabase.auth.get_user(token)

        if not response.user:
            raise HTTPException(
                status_code=401,
                detail="Invalid or expired token",
            )

        return response.user

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
        )