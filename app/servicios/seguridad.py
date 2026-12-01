import hashlib
import hmac
import secrets

ITERACIONES = 600_000
TAMANO_SAL = 16


def generar_hash(contrasena: str) -> str:
    sal = secrets.token_bytes(TAMANO_SAL)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, ITERACIONES
    )
    return f"pbkdf2_sha256${ITERACIONES}${sal.hex()}${derivado.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    try:
        algoritmo, iteraciones_texto, sal_hex, hash_hex = hash_guardado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        iteraciones = int(iteraciones_texto)
        if iteraciones < 1:
            return False
        esperado = bytes.fromhex(hash_hex)
        sal = bytes.fromhex(sal_hex)
    except (ValueError, TypeError):
        return False
    calculado = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, iteraciones
    )
    return hmac.compare_digest(calculado, esperado)
