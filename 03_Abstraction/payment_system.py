from abc import ABC, abstractmethod
class Payment(ABC):
    valid_statuses=["Pending","Completed","Failed"]
    def __init__(self, amount, payer):
        self.amount = amount
        self.payer = payer
        self.__status = "Pending"
    @property
    def status(self):
        return self.__status
    @status.setter
    def status(self,value):
        if value not in self.valid_statuses:
            raise ValueError(f"Invalid status: {value}. Must be one of {self.valid_statuses}")
        self.__status = value
    @abstractmethod
    def process_payment(self):
        pass

    def display_payment(self):
        print("Payment amount is: ",self.amount)
        print("Payer of the payment is: ",self.payer)
        print("Status of payment is: ",self.status)
class CreditCardPayment(Payment):
    def __init__(self, amount, payer, card_number):
        super().__init__(amount, payer)
        self.card_number = card_number
    def process_payment(self):
        print(f"Processing credit card payment for {self.payer} using card ending in {self.card_number[-4:]}...")
        self.status = "Completed"

class CashPayment(Payment):
    def __init__(self, amount, payer):
        super().__init__(amount, payer)

    def process_payment(self):
        print(f"Processing cash payment for {self.payer}... cash received.")
        self.status = "Completed"

class OnlinePayment(Payment):
    def __init__(self, amount, payer, email):
        super().__init__(amount, payer)
        self.email = email

    def process_payment(self):
        print(f"Processing online payment for {self.payer} via {self.email}...")
        self.status = "Completed"

def process_all(payments):
    for payment in payments:
        payment.process_payment()
        payment.display_payment()

payments = [
        CreditCardPayment(150.00, "Alice", "4111111111111234"),
        CashPayment(50.00, "Bob"),
        OnlinePayment(200.00, "Charlie", "charlie@example.com"),
        CreditCardPayment(300.00, "Diana", "5500000000000004"),
    ]
process_all(payments)




