from abc import ABC,abstractmethod

class Discount(ABC):
    @abstractmethod
    def apply_discount(self,amount:float) -> float:
        pass 
class TenPercentDiscount(Discount):
    def apply_discount(self,amount:float) -> float:
        return amount - (amount * 0.1)

class HundredDiscount(Discount):
    def apply_discount(self,amount:float) -> float:
        return amount - 100

obj = TenPercentDiscount()
print(obj.apply_discount(1000))

obj2 = HundredDiscount()
print(obj2.apply_discount(100))

