"""Validación de firmas contra la Trust List local (con verificación criptográfica real)."""
import json
from pathlib import Path
from src.crypto.ed25519_signer import SovereignSigner


class LedgerValidator:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            self.ledger_path = Path(__file__).resolve().parent.parent.parent / "ledger" / "nodos_confiables.json"
        else:
            self.ledger_path = Path(ledger_path)

    def _load_ledger(self) -> dict:
        if not self.ledger_path.exists():
            return {"trusted_nodes": []}
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def is_node_trusted(self, node_id: str) -> bool:
        data = self._load_ledger()
        nodes = [n["node_id"] for n in data.get("trusted_nodes", [])]
        return node_id in nodes

    def get_public_key(self, node_id: str) -> str | None:
        data = self._load_ledger()
        for n in data.get("trusted_nodes", []):
            if n["node_id"] == node_id:
                return n.get("public_key_ed25519")
        return None

    def verify_signed_payload(self, node_id: str, payload: bytes, signature: bytes) -> bool:
        """Verifica que un payload firmado provenga de un nodo confiable, con firma criptográfica válida."""
        if not self.is_node_trusted(node_id):
            return False
        public_key_hex = self.get_public_key(node_id)
        if not public_key_hex:
            return False
        return SovereignSigner.verify(payload, signature, public_key_hex)
