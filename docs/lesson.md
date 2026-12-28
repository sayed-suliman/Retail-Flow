# How many orders are in ten rows?

In a web shop an order can contain several products. The exported spreadsheet repeats the invoice number on each product line. Start by finding the boundary between the first two invoices.

## Read lessons/preview.py in order

1. The import lets us call read_orders, a function defined in retailflow/source.py.
2. sample is a variable. Calling read_orders(limit=10) gives it a pandas DataFrame, a table with named columns. The argument limits how much we read.
3. shape gives a pair of numbers, rows first and columns second. columns.tolist() gives the headers as a Python list.
4. The inner brackets make a list of four names. The outer brackets select them from the table. copy() gives you a separate table for experiments.
5. Multiplying two columns calculates a value on each row. The first row has six units at £2.55 each, giving £15.30. This preview uses floating point. We will use decimal money in the database.
6. nunique() counts different non-missing values. sum() adds the numbers. These operations answer different questions.

The first seven lines share invoice 536365, two belong to 536366 and one belongs to 536367. The sample stops mid-invoice. £215.40 covers only these ten lines.

## Try before looking

Change the limit to 7, then 8. Predict the invoice count before each run. Change it back to 10. Add a print statement that totals the number of units. Try using the existing sum line as a guide.

## Check your work

Seven lines give one invoice and eight lines give two. For ten lines this prints 84.

```python
print("Units", lines["Quantity"].sum())
```

## How the reader works

Path resolves the project folder relative to source.py. The with block opens the outer ZIP and closes it automatically. BytesIO holds the workbook bytes in memory like a file. read_excel interprets those bytes. Identifiers are treated as text because they can contain letters. A limit of None reads all rows.

## Why the full profile matters

An invoice number beginning with C marks a cancellation. Count both the lines affected and the distinct cancellation invoice numbers. Compare negative quantity lines with cancellation lines. Different totals warn us that a negative quantity alone is an unreliable cancellation rule. Inspect exceptions before deciding how to classify them.

Missing customer IDs affect customer analysis. They do not automatically invalidate sales. Keep the raw source unchanged so every cleaning decision is reversible.
