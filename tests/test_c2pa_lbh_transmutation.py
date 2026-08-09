import unittest
from src.crypto.ledger_validator import LedgerValidator

class TestSovereignLedger(unittest.TestCase):
    def test_node_validation(self):
        validator = LedgerValidator()
        self.assertTrue(validator.is_node_trusted("Nodo A16-SanMiguel-SV"))

if __name__ == "__main__":
    unittest.main()
