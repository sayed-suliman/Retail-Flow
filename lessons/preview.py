"""Start here. Change the sample size and run this file again."""
from retailflow.source import read_orders

# A DataFrame is a table in memory. Each row here represents one invoice line.
sample = read_orders(limit=10)

print("Rows and columns", sample.shape)
print("Column names", sample.columns.tolist())

# Keep only the columns we need for the question.
lines = sample[["InvoiceNo", "StockCode", "Quantity", "UnitPrice"]].copy()
lines["LineValue"] = lines["Quantity"] * lines["UnitPrice"]
print(lines.to_string(index=False))

print("Distinct invoice numbers", lines["InvoiceNo"].nunique())
print("Sample value in GBP", round(lines["LineValue"].sum(), 2))
print("Sample Head: ", sample.head)

# Exercise: print the sum of Quantity. Predict it first.
