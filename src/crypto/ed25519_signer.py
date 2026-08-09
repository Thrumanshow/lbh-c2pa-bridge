"""Firma criptográfica soberana para nodos Edge, usando Ed25519 real (PyNaCl)."""
from pathlib import Path
from nacl.signing import SigningKey, VerifyKey
from nacl.exceptions import BadSignatureError


class SovereignSigner:
    def __init__(self, node_id: str, secrets_path: str = None):
        self.node_id = node_id
        self.secrets_path = Path(secrets_path) if secrets_path else Path.home() / ".lbh_c2pa_bridge_secrets"
        self._signing_key = self._load_signing_key()

    def _load_signing_key(self) -> SigningKey:
        if not self.secrets_path.exists():
            raise FileNotFoundError(f"No se encontró la clave privada en {self.secrets_path}")
        with open(self.secrets_path, "r") as f:
            for line in f:
                if line.startswith("LBH_NODE_A16_ED25519_PRIVATE="):
                    private_hex = line.strip().split("=", 1)[1]
                    return SigningKey(bytes.fromhex(private_hex))
        raise ValueError("No se encontró la clave privada en el archivo de secrets.")

    def sign_payload(self, payload: bytes) -> bytes:
        """Firma el payload y devuelve solo la firma (64 bytes), separada del mensaje."""
        signed = self._signing_key.sign(payload)
        return signed.signature

    def get_public_key_hex(self) -> str:
        return self._signing_key.verify_key.encode().hex()

    @staticmethod
    def verify(payload: bytes, signature: bytes, public_key_hex: str) -> bool:
        """Verifica una firma contra un payload y una clave pública dadas."""
        try:
            verify_key = VerifyKey(bytes.fromhex(public_key_hex))
            verify_key.verify(payload, signature)
            return True
        except BadSignatureError:
            return False
