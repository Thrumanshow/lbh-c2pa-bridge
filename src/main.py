"""CLI / Daemon de entrada para la firma y verificación soberana."""
from crypto.ledger_validator import LedgerValidator

def main():
    print("=== HormigasAIS: LBH-C2PA Sovereign Bridge ===")
    validator = LedgerValidator()
    node = "Nodo A16-SanMiguel-SV"

    if validator.is_node_trusted(node):
        print(f"[OK] El nodo '{node}' está AUTORIZADO en el Ledger Soberano.")
    else:
        print(f"[ERROR] Nodo '{node}' NO verificado.")

if __name__ == "__main__":
    main()
