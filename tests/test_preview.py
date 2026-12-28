import unittest
from retailflow.source import read_orders
from lessons.profile_data import profile


class RetailChecks(unittest.TestCase):
    def test_first_ten(self):
        sample = read_orders(limit=10)
        self.assertEqual(sample.shape, (10, 8))
        self.assertEqual(profile(sample)["distinct_invoice_numbers"], 3)
        self.assertAlmostEqual((sample.Quantity * sample.UnitPrice).sum(), 215.40)

    def test_two_cancelled_lines_can_share_one_invoice(self):
        sample = read_orders(limit=3)
        sample["InvoiceNo"] = ["C1", "C1", "2"]
        sample["Quantity"] = [-1, -1, -1]
        counts = profile(sample)
        self.assertEqual(counts["cancellation_invoices"], 1)
        self.assertEqual(counts["cancellation_lines"], 2)
        self.assertEqual(counts["negative_quantity_lines"], 3)
