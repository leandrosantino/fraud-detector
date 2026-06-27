
normalization = {
  "max_amount": 10000,
  "max_installments": 12,
  "amount_vs_avg_ratio": 10,
  "max_minutes": 1440,
  "max_km": 1000,
  "max_tx_count_24h": 20,
  "max_merchant_avg_amount": 10000
}

def vectorization(pyload: dict):
    vector = []
    
    vector.append(clamp(pyload['transaction']['amount'] /normalization['max_amount'] ))
    
    return vector


def clamp(valor, minimo = 0, maximo = 1):
    return max(minimo, min(valor, maximo))