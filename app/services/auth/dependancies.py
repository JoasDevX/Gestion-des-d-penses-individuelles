from fastapi import Request, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from app.services.auth.config import SECRET_KEY, ALGORITHM
from app.models.user import User
from app.core.database import SessionLocal

# Keep oauth2_scheme for compatibility with OAuth2 flows if needed elsewhere
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(request: Request):
    """Récupère l'utilisateur courant.

    Le token peut être fourni soit via l'en-tête Authorization: Bearer <token>,
    soit via le cookie `access_token` (utilisé par les formulaires HTML).
    """
    token = None

    # 1) Authorization header (Bearer)
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ", 1)[1]
    else:
        # 2) Cookie
        token = request.cookies.get("access_token")

    if not token:
        raise HTTPException(status_code=401, detail="Token manquant")

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        db = SessionLocal()
        user = db.query(User).filter(User.id == user_id).first()
        if user is None:
            raise HTTPException(status_code=401, detail="Utilisateur non trouvé")
        return user
    except JWTError:
        raise HTTPException(status_code=403, detail="Token invalide")