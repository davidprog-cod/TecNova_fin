from fastapi import APIRouter
from ..models.schemas import LoginRequest
from ..services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/login")
def login(credenciales: LoginRequest):
    return AuthService.login(credenciales)