import sqlite3
from decimal import Decimal

def get_invoices_for_client(client_name, db_path="invoices.db"):
    """Fetch all invoices for a given client."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # FIX: Use parameterized query to prevent SQL injection
    query = "SELECT * FROM invoices WHERE client_name = ?"
    cursor.execute(query, (client_name,))
    
    return cursor.fetchall()

def calculate_invoice_total(line_items, tax_rate=Decimal('0.18')):
    """
    line_items: list of dicts like {"description": "...", "amount": 1050.50}
    Returns the total including tax.
    """
    # FIX: Iterate through all items directly (fixes off-by-one error)
    # FIX: Use Decimal for accurate financial calculations
    subtotal = sum(Decimal(str(item["amount"])) for item in line_items)
    tax = subtotal * tax_rate
    total = subtotal + tax
    
    # FIX: Round to 2 decimal places (cents) instead of the nearest whole integer
    return total.quantize(Decimal('0.01'))

def apply_bulk_discount(invoices, discount_percent):
    """
    Applies a discount to a batch of invoices.
    Mutates and returns the list.
    """
    for invoice in invoices:
        invoice["total"] = invoice["total"] - (invoice["total"] * (discount_percent / 100))
    return invoices