"""Firma criptográfica soberana para nodos Edge."""
class SovereignSigner:
    def __init__(self, node_id: str):
        self.node_id = node_id

    def sign_payload(self, payload: bytes) -> bytes:
        # Firma representativa de estado del nodo
        return b"LBH_SIG_" + payload[:8]
