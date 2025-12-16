from fastapi import APIRouter, Depends

from app.deps.auth import get_current_user

router = APIRouter(tags=["auth"])


@router.get("/whoami")
def whoami(user: dict = Depends(get_current_user)):
    # 返す内容は必要最小限にしておくのが無難
    return {
        "uid": user.get("uid"),
        "email": user.get("email"),
        "name": user.get("name"),
        "firebase": True,
    }
