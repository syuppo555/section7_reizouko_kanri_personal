import json
import os
import logging
from typing import Optional, Any

import firebase_admin
from firebase_admin import credentials

logger = logging.getLogger(__name__)


def _log_sa_info(info: dict[str, Any], source: str) -> None:
    """
    サービスアカウント情報のうち、機密ではない最小限のみログ出力する。
    private_key 等は絶対に出さない。
    """
    project_id = info.get("project_id")
    client_email = info.get("client_email")
    sa_type = info.get("type")

    # 開発環境のみ出す（必要なら条件を外しても良い）
    if os.getenv("APP_ENV", "development") == "development":
        logger.info(
            "Firebase Admin SA loaded (%s): type=%s project_id=%s client_email=%s",
            source,
            sa_type,
            project_id,
            client_email,
        )


def init_firebase_admin() -> None:
    """
    Firebase Admin SDK を一度だけ初期化する。
    優先順位:
      1) FIREBASE_CREDENTIALS_PATH (サービスアカウントJSONファイルのパス)
      2) FIREBASE_SERVICE_ACCOUNT_JSON (サービスアカウントJSON文字列)
    """
    try:
        firebase_admin.get_app()
        return  # 既に初期化済み
    except ValueError:
        pass

    cred: Optional[credentials.Base] = None

    path = os.getenv("FIREBASE_CREDENTIALS_PATH") or os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if path:
        # JSONファイルから読み込み（ログは project_id / client_email のみ）
        try:
            with open(path, "r", encoding="utf-8") as f:
                info = json.load(f)
            _log_sa_info(info, source=f"file:{path}")
        except Exception as e:
            raise RuntimeError(f"Failed to read service account file: {path} ({e})")

        cred = credentials.Certificate(path)

    else:
        raw = os.getenv("FIREBASE_SERVICE_ACCOUNT_JSON")
        if raw:
            info = json.loads(raw)
            _log_sa_info(info, source="env:FIREBASE_SERVICE_ACCOUNT_JSON")
            cred = credentials.Certificate(info)

    if cred is None:
        raise RuntimeError(
            "Firebase Admin credentials not set. "
            "Set FIREBASE_CREDENTIALS_PATH (recommended) or FIREBASE_SERVICE_ACCOUNT_JSON."
        )

    firebase_admin.initialize_app(cred)
    logger.info("Firebase Admin initialized.")
