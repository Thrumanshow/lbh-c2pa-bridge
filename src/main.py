"""CLI / Daemon de entrada para la firma y verificación soberana."""
from src.crypto.ledger_validator import LedgerValidator
from src.crypto.ed25519_signer import SovereignSigner


def main():
    print("=== HormigasAIS: LBH-C2PA Sovereign Bridge ===")

    node = "Nodo A16-SanMiguel-SV"
    validator = LedgerValidator()

    if not validator.is_node_trusted(node):
        print(f"[ERROR] Nodo '{node}' NO verificado en el Ledger Soberano.")
        return

    print(f"[OK] El nodo '{node}' está AUTORIZADO en el Ledger Soberano.")

    signer = SovereignSigner(node)
    payload = b"Prueba de integridad LBH - HormigasAIS Nodo A16"
    signature = signer.sign_payload(payload)

    print(f"[FIRMA] Payload firmado ({len(signature)} bytes de firma Ed25519).")

    is_valid = validator.verify_signed_payload(node, payload, signature)
    if is_valid:
        print("[OK] Firma verificada correctamente contra la clave pública del Ledger.")
    else:
        print("[ERROR] La firma NO pudo ser verificada.")


if __name__ == "__main__":
    main()
