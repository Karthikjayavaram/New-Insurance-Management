from abc import ABC, abstractmethod


class Customer:
    def __init__(self,customer_id:int,email:str,name:str):
        self.customer_id = customer_id
        self.email = email
        self.name = name
    
class Account(ABC):
    def __init__(self, account_number: str, opening_balance: float,customer:Customer):
        if opening_balance < 0:
            print("Opening balance cannot be negative. Setting to 0.")
        self.account_number = account_number
        self.balance = opening_balance
        self.customer = customer

    def deposit(self, amount: float):
        if amount <= 0:
            print("Deposit amount must be positive.")
        else:
            self.balance += amount
            print(f"Deposit of Rs{amount} successful.")

    @abstractmethod
    def withdraw(self, amount: float):
        pass

    def get_balance(self) -> float:
        return self.balance


class SavingsAccount(Account):
    MINIMUM_BALANCE = 1000

    def withdraw(self, amount: float):
        # TODO: validate amount and preserve minimum balance
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient funds for withdrawal.")
        elif self.balance - amount < self.MINIMUM_BALANCE:
            print("Withdrawal can violate minimum balance requirement.")
        else:
            self.balance -= amount
            print(f"Withdrawal of Rs{amount} successful.")


class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 5000

    def withdraw(self, amount: float):
        # TODO: allow balance to go down to -5000, but not below
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.balance - amount < -self.OVERDRAFT_LIMIT:
            print("Withdrawal exceeds overdraft limit.")
        else:
            self.balance -= amount
            print(f"Withdrawal of Rs{amount} successful.")

class SalaryAccount(Account):
    def withdraw(self,amount):
        if amount <=0 :
            print("Withdrawal amount must be positive.")
        elif self.balance - amount < 0:
            print("Withdrawal can violate minimum balance requirement.")
        else:
            self.balance-=amount
            print(f"Amount withdrawn successfully Rs{amount}")

class AccountFactory:
    @staticmethod
    def create_account(account_type,account_number,opening_balance):
        if account_type == "savings":
            return SavingsAccount(account_number,opening_balance)
        elif account_type == "current":
            return CurrentAccount(account_number,opening_balance)           
        elif account_type == "salary":
            return SalaryAccount(account_number,opening_balance)
        else:
            raise ValueError(f"Invalid account type: {account_type}")

class TransactionRepository:
    def __init__(self):
        self.transactions = []
    
    def save(self,transaction):
        self.transactions.append(transaction)
    
    def get_all(self):
        return self.transactions    

class AuditLogger:
    _instance = None
    _messages = None
    def __init__(self):
        if AuditLogger._messages is None :
            AuditLogger._messages = []

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def log(self, message: str):
        AuditLogger._messages.append(message)

class NotificationService(ABC):
    @abstractmethod
    def send_notification(self,message):
        pass

class ConsoleNotificationSerice(NotificationService):
    def send_notification(self,message):
        print(f"Notification: {message}")

class NotificationDecorator(NotificationService):
    def __init__(self, service: NotificationService):
        self.service = service


class SMSNotificationDecorator(NotificationDecorator):
    def send_notification(self, message: str):
       print(f"Sending SMS notification: {message}")
       self.service.send_notification(message)


class EmailNotificationDecorator(NotificationDecorator):
    def send_notification(self, message: str):
        print(f"Sending email notification: {message}")
        self.service.send_notification(message)

        
class TransactionService:
    def __init__(self, repository: TransactionRepository,
                 notification_service: NotificationService,
                 audit_logger: AuditLogger):

        self.repository = repository
        self.notification_service = notification_service
        self.audit_logger = audit_logger

    def deposit(self, account: Account, amount: float):
        try:
            account.deposit(amount)

            message = f"Deposited Rs{amount} to account {account.account_number}"

            self.repository.save(message)
            self.notification_service.send_notification(message)
            self.audit_logger.log(message)

        except ValueError as e:
            self.audit_logger.log(
                f"Deposit rejected for account {account.account_number}: {e}"
            )
            raise

    def withdraw(self, account: Account, amount: float):
        try:
            account.withdraw(amount)

            message = f"Withdrawal of Rs{amount} from account {account.account_number} successful."

            self.repository.save(message)
            self.notification_service.send_notification(message)
            self.audit_logger.log(message)

        except ValueError as e:
            self.audit_logger.log(
                f"Withdrawal rejected for account {account.account_number}: {e}"
            )
            raise

        



