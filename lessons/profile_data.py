"""Read the entire workbook and save a summary. Run after lesson 01."""
import json
from retailflow.source import read_orders, ROOT


def profile(rows):
    invoices = rows["InvoiceNo"]
    cancellations = invoices.str.upper().str.startswith("C", na=False)
    return {
        "invoice_lines": len(rows),
        "columns": len(rows.columns),
        "distinct_invoice_numbers": int(invoices.nunique()),
        "cancellation_invoices": int(invoices[cancellations].nunique()),
        "cancellation_lines": int(cancellations.sum()),
        "distinct_known_customers": int(rows["CustomerID"].nunique()),
        "lines_without_customer_id": int(rows["CustomerID"].isna().sum()),
        "distinct_country_labels": int(rows["Country"].nunique()),
        "negative_quantity_lines": int((rows["Quantity"] < 0).sum()),
        "first_timestamp": str(rows["InvoiceDate"].min()),
        "last_timestamp": str(rows["InvoiceDate"].max()),
    }


if __name__ == "__main__":
    print("Reading every row. This may take a few minutes.")
    result = profile(read_orders())
    report = ROOT / "reports" / "profile.json"
    report.parent.mkdir(exist_ok=True)
    summary = json.dumps(result, indent=2)
    report.write_text(summary + "\n", encoding="utf-8")
    print(summary)
    print("Saved", report)
