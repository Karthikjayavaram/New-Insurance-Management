from abc import ABC, abstractmethod
class Printer(ABC):
    @abstractmethod
    def print(self, text:str) -> str:
        pass

class Scanner(ABC):
    @abstractmethod
    def scan(self, text:str) -> str:
        pass

class BasicPrinter(Printer):
    def print(self, text:str) -> str:
        return f"Printing: {text}"

obj1 = BasicPrinter()
print(obj1.print("Hello World"))
    