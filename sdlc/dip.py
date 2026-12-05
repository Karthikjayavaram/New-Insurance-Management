from abc import ABC, abstractmethod 

class Notifier(ABC):
    @abstractmethod
    def send (self, message:str) -> str:
        pass

class EmailNotifier(Notifier):
    def send(self,message:str) -> str:
        return f"Sending Email: {message}"

class SMSNotifier(Notifier):
    def send(self,message:str) -> str:
        return f"Sending SMS: {message}"
class OrderService:
    def __init__(self, notifier:Notifier):
        self.notifier = notifier

    def place_order(self, order_id:int):
        # Logic to place the order
        return self.notifier.send(f"Order {order_id} has been placed.")

obj1 = EmailNotifier()
obj2 = SMSNotifier()        

order_service1 = OrderService(obj1)
order_service2 = OrderService(obj2)

print(order_service1.place_order(123))
print(order_service2.place_order(456))