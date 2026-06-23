from decimal import Decimal
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile
from slugify import slugify

from app.core.config import settings


def fa_money(value: Decimal | int | float | None) -> str:
    if value is None:
        value = 0
    try:
        n = int(value)
    except Exception:
        n = 0
    return f"{n:,}".replace(",", "٬") + " تومان"


def make_slug(text: str, fallback: str = "item") -> str:
    base = slugify(text, allow_unicode=True) or fallback
    return base[:180]


async def save_upload(file: UploadFile | None, folder: str = "general") -> str | None:
    if not file or not file.filename:
        return None
    ext = Path(file.filename).suffix.lower()
    if ext not in {".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"}:
        raise ValueError("فرمت فایل تصویر مجاز نیست")
    target_dir = settings.upload_path / folder
    target_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid4().hex}{ext}"
    target = target_dir / filename
    content = await file.read()
    target.write_bytes(content)
    return f"/static/uploads/{folder}/{filename}"
