import unittest
from src.crypto.ledger_validator import LedgerValidator
from src.crypto.ed25519_signer import SovereignSigner


class TestSovereignLedger(unittest.TestCase):
    def test_node_validation(self):
        validator = LedgerValidator()
        self.assertTrue(validator.is_node_trusted("Nodo A16-SanMiguel-SV"))

    def test_untrusted_node_rejected(self):
        validator = LedgerValidator()
        self.assertFalse(validator.is_node_trusted("Nodo-Impostor-XX"))


class TestSovereignSigning(unittest.TestCase):
    def setUp(self):
        self.signer = SovereignSigner("Nodo A16-SanMiguel-SV")
        self.validator = LedgerValidator()
        self.payload = b"HormigasAIS test payload - integridad LBH"

    def test_sign_and_verify_valid(self):
        signature = self.signer.sign_payload(self.payload)
        is_valid = self.validator.verify_signed_payload(
            "Nodo A16-SanMiguel-SV", self.payload, signature
        )
        self.assertTrue(is_valid)

    def test_tampered_payload_fails(self):
        signature = self.signer.sign_payload(self.payload)
        tampered = b"HormigasAIS test payload - integridad LBH modificada"
        is_valid = self.validator.verify_signed_payload(
            "Nodo A16-SanMiguel-SV", tampered, signature
        )
        self.assertFalse(is_valid)

    def test_untrusted_signer_rejected(self):
        signature = self.signer.sign_payload(self.payload)
        is_valid = self.validator.verify_signed_payload(
            "Nodo-Impostor-XX", self.payload, signature
        )
        self.assertFalse(is_valid)


if __name__ == "__main__":
    unittest.main()
