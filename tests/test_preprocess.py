import pandas as pd
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.preprocess import clean_data, create_rfm

def test_clean_data():
    data = {
        "Invoice": ["A1", "C2"],
        "Quantity": [1, -1],
        "Price": [10, 0],
        "Customer ID": [123, None],
        "InvoiceDate": ["2021-01-01", "2021-01-02"]
    }
    df = pd.DataFrame(data)
    cleaned = clean_data(df)
    assert cleaned.shape[0] == 1  # hanya 1 baris valid
