from fastapi import APIRouter ,HTTPException,Depends,Response
from fastapi_auth.schemas import AuthRequest
from fastapi_auth.supabase_client import supabase
from fastapi_auth.dependencies import get_current_user

router=APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/signup",status_code=201)
def signup(data : AuthRequest):
    if not data.email or not data.password:
        raise HTTPException(
            status_code=400,
            detail="Email and Password are requried"
        )
    try:
        response=supabase.auth.sign_up({
            "email":data.email,
            "password": data.password
        })
        return {
            "user": response.user
        }
    except Exception :
        raise HTTPException(
            status_code=400,
            detail="Unable to create account"
        )

@router.post("/login")
def login(data: AuthRequest):

    if not data.email or not data.password:
        raise HTTPException(
            status_code=400,
            detail="Email and password are required"
        )

    try:
        response = supabase.auth.sign_in_with_password({
            "email": data.email,
            "password": data.password
        })

        if not response.session:
            raise HTTPException(
                status_code=401,
                detail="Invalid login credentials"
            )

        return {
            "access_token": response.session.access_token,
            "refresh_token": response.session.refresh_token
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid login credentials"
        )

@router.post("/logout", status_code=204)
def logout(
    user=Depends(get_current_user),
):
    supabase.auth.sign_out()

    return Response(status_code=204)    