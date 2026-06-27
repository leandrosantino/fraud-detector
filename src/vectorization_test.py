from vectorization import vectorization, clamp
import pytest

class TestVectorizationModule:
    
    def test_clamp(self):
        assert clamp(5) == 1 
        assert clamp(-1) == 0
        assert clamp(0.2) == pytest.approx(0.2)
    
    def test_amont_convertion(self):
        vector = vectorization(self.pyload)
        assert vector[0] == pytest.approx(0.004112)
        
    pyload = {
        "id": "tx-1329056812",
        "transaction": {
            "amount": 41.12,
            "installments": 2,
            "requested_at": "2026-03-11T18:45:53Z"
        },
        "customer": {
            "avg_amount": 82.24,
            "tx_count_24h": 3,
            "known_merchants": [
                "MERC-003",
                "MERC-016"
            ]
        },
        "merchant": {
            "id": "MERC-016",
            "mcc": "5411",
            "avg_amount": 60.25
        },
        "terminal": {
            "is_online": False,
            "card_present": True,
            "km_from_home": 29.2331036248
        },
        "last_transaction": None
    }
