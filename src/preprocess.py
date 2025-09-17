# %%
import pandas as pd
import datetime as dt

def load_data(path: str) -> pd.DataFrame:
    """Load dataset dari CSV"""
    return pd.read_csv(path)

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Membersihkan dataset"""
    # Customer ID ke numeric
    df["Customer ID"] = pd.to_numeric(df["Customer ID"], errors="coerce")
    df = df.dropna(subset=["Customer ID"])
    df["Customer ID"] = df["Customer ID"].astype(int)

    # Filter invoice (exclude credit note yang ada 'C')
    df = df[~df["Invoice"].str.contains("C", na=False)]

    # Filter quantity & price positif
    df = df[df["Quantity"] > 0]
    df = df[df["Price"] > 0]

    # Konversi tanggal
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    return df

def create_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """Membuat tabel RFM"""
    df["total_price"] = df["Quantity"] * df["Price"]
    snapshot_date = df["InvoiceDate"].max() + dt.timedelta(days=1)

    rfm = df.groupby("Customer ID").agg({
        "InvoiceDate": lambda date: (snapshot_date - date.max()).days,
        "Invoice": "nunique",
        "total_price": "sum"
    })

    rfm.rename(columns={
        "InvoiceDate": "Recency",
        "Invoice": "Frequency",
        "total_price": "Monetary"
    }, inplace=True)

    return rfm

print("Program selesai ✅")
