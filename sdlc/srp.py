class Invoice:
     def __init__(self,amount:float):
         self.amount = amount
class InvoicePrinter:
    def print_invoice(self,invoice:Invoice) -> None:
        print(f"total due is : Rs{invoice.amount}")

obj = Invoice(100)
printer = InvoicePrinter()
printer.print_invoice(obj)