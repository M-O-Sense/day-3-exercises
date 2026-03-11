invoices = [10000, 5489, 239, 888885, 15987320, 758493, 54300, 84333, 99.99, 76999.99]

flagged = [invoice for invoice in invoices if invoice > 10000 or invoice % 100 == 0]
print(flagged)