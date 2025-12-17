from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from firebase_admin import auth as fb_auth

from app.core.firebase_admin import init_firebase_admin

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    creds: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict:
    """
    Authorization: Bearer <ID_TOKEN> を検証し、claims を返す
    """
    if creds is None or creds.scheme.lower() != "bearer" or not creds.credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid Authorization header",
            headers={"WWW-Authenticate": "Bearer"},
        )

    init_firebase_admin()

    token = creds.credentials
    try:
        # check_revoked=True にすると、失効トークンも弾けます（少し重くなるが実務向き）
        decoded = fb_auth.verify_id_token(token, check_revoked=True)
        return decoded  # 例: {"uid": "...", "email": "...", ...}
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
