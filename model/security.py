"""Хэширование паролей родителей."""
import hashlib
import os


def хэшПароля(пароль: str) -> str:
    соль = os.urandom(8).hex()
    хэш = hashlib.pbkdf2_hmac("sha256", пароль.encode("utf-8"), соль.encode("ascii"), 50_000).hex()
    return f"{соль}${хэш}"


def проверитьПароль(пароль: str, сохранённый: str) -> bool:
    if not сохранённый or "$" not in сохранённый:
        return False
    соль, хэш = сохранённый.split("$", 1)
    проверка = hashlib.pbkdf2_hmac("sha256", пароль.encode("utf-8"), соль.encode("ascii"), 50_000).hex()
    return проверка == хэш
