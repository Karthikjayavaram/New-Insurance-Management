class PaymentMethod:
    def pay(self,amount:float) -> str:
        return f"paid Rs{amount}"

class UPIPayment(PaymentMethod):
    def pay(self,amount:float) -> str:
        return f"paid Rs{amount} via UPI"

class CardPayment(PaymentMethod):
    def pay(self,amount:float) -> str:
        return f"paid Rs{amount} via Card"

def checkout(payment_method:PaymentMethod,amount:float):
    return payment_method.pay(amount)

obj1 = PaymentMethod()
obj2 = UPIPayment()

obj3 = CardPayment()

print(checkout(obj1, 100))
print(checkout(obj2, 100))
print(checkout(obj3, 100))