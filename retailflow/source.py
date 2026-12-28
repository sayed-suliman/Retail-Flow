"""Shared reader for the first two lessons."""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "raw" / "online+retail.zip"


def read_orders(limit=None):
    if not SOURCE.is_file():
        raise SystemExit(f"Copy the original dataset ZIP to {SOURCE}")
    with ZipFile(SOURCE) as archive:
        workbook = BytesIO(archive.read("Online Retail.xlsx"))
    return pd.read_excel(
        workbook, engine="openpyxl", nrows=limit,
        dtype={"InvoiceNo": "string", "StockCode": "string", "CustomerID": "string"},
    )
