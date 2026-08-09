"""Validación de firmas contra la Trust List local."""
import json
from pathlib import Path

class LedgerValidator:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # Resolución dinámica relativa a la raíz del repo (no depende del cwd)
            self.ledger_path = Path(__file__).resolve().parent.parent.parent / "ledger" / "nodos_confiables.json"
        else:
            self.ledger_path = Path(ledger_path)

    def is_node_trusted(self, node_id: str) -> bool:
        if not self.ledger_path.exists():
            return False
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            nodes = [n["node_id"] for n in data.get("trusted_nodes", [])]
            return node_id in nodes
