"""
Procesador de Edge: extrae manifiesto C2PA nativo, firma con la identidad
persistida del nodo (Ed25519 real), y valida contra el Ledger Soberano
antes de declarar consenso.
"""
import sys
import json
import time
import hashlib
import mimetypes
from pathlib import Path

# Asegura que el binding nativo (junto a este archivo) sea importable
# sin depender del directorio desde el que se ejecute el script.
_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import lbh_c2pa_native
from src.crypto.ed25519_signer import SovereignSigner
from src.crypto.ledger_validator import LedgerValidator

NODE_ID = "Nodo A16-SanMiguel-SV"
LOG_FILE = Path(__file__).resolve().parent.parent.parent / "guardia_nocturna.log"

_MIME_MAP = {
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".png": "image/png", ".webp": "image/webp",
}


def guess_mime(filepath: Path) -> str:
    mime, _ = mimetypes.guess_type(str(filepath))
    if mime:
        return mime
    ext = filepath.suffix.lower()
    if ext in _MIME_MAP:
        return _MIME_MAP[ext]
    raise ValueError(f"No se pudo determinar el MIME type de {filepath.name}")


def process_file(filepath: str, signer: SovereignSigner, validator: LedgerValidator):
    path = Path(filepath)
    if not path.exists():
        print(f"⚠️ Archivo ausente: {filepath}")
        return

    try:
        mime_type = guess_mime(path)
    except ValueError as e:
        print(f"⚠️ {e}")
        return

    data = path.read_bytes()

    try:
        manifest_json = lbh_c2pa_native.read_manifest_from_bytes(data, mime_type)
    except Exception as e:
        print(f"⚠️ Sin manifiesto C2PA válido en {path.name}: {e}")
        return

    manifest_hash = hashlib.sha256(manifest_json.encode("utf-8")).hexdigest()
    signature = signer.sign_payload(manifest_json.encode("utf-8"))

    is_valid = validator.verify_signed_payload(
        NODE_ID, manifest_json.encode("utf-8"), signature
    )

    feromona = {
        "timestamp": time.time(),
        "origin": NODE_ID,
        "target": str(path),
        "lbh_sig": signature.hex(),
        "manifest_sha256": manifest_hash,
        "consensus_valid": is_valid,
    }

    with open(LOG_FILE, "a") as log:
        log.write(f"📡 [XOXO-BUS] FEROMONA_EMITIDA -> {json.dumps(feromona)}\n")

    status = "🟢 ACEPTADO" if is_valid else "🔴 RECHAZADO"
    print(f"{status} | Target: {path.name} | Sig: {signature.hex()[:16]}...")


def main():
    signer = SovereignSigner(NODE_ID)
    validator = LedgerValidator()

    # Permite pasar archivos por línea de comandos; si no hay argumentos,
    # usa la lista por defecto (útil para pruebas locales).
    targets = sys.argv[1:] if len(sys.argv) > 1 else ["e.png"]

    for f in targets:
        process_file(f, signer, validator)


if __name__ == "__main__":
    main()
