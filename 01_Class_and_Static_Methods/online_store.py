class OnlineStore:
    store_name = "TechMart"
    total_products = 0
    def __init__(self,product_name,price,quantity):
        self.product_name=product_name
        self.price=price
        self.quantity=quantity
        OnlineStore.total_products +=1
    def display(self):
        print("Prodeuct name is: ",self.product_name)
        print("Price of the product is: ",self.price)
        print("Available quantity of product is: ",self.quantity)
        print("Store name is: ",self.store_name)
    def sell(self,amount):
        if self.quantity >=amount:
            self.quantity=self.quantity-amount
            print("Remaining product quantity is: ",self.quantity,"after selling ",amount)
        else:
            print("Incorrect data for purchase!")
            print("Enter your amount again.")
    @classmethod
    def change_store_name(cls,new_name):
        cls.store_name = new_name
        print("The new name of the store is: ",new_name)
    @classmethod
    def show_total_products(cls):
        print("The number of products created is: ",cls.total_products)
    @staticmethod
    def valid_price(price1):
        if price1>0:
            return True
        else:
            return False
    @staticmethod
    def calculate_discount(price1, percentage):
        discount_amount = price1 * percentage / 100
        discounted_price = price1 - discount_amount
        print("Discounted price is: ",discounted_price)
        return discounted_price
item1=OnlineStore("Laptop",120000,10)
item2=OnlineStore("Mouse",2500,20)
item3=OnlineStore("Keyboard",5000,15)
item1.display()
item2.display()
item3.display()
item1.sell(3)
item2.sell(5)
item1.display()
item2.display()
item3.display()
OnlineStore.change_store_name("FutureTech")
item1.display()
item2.display()
item3.display()
OnlineStore.show_total_products()
price1=int(input("enter valid price: "))
print(OnlineStore.valid_price(price1))
percentage=int(input("enter discount percentage you want: "))
print(OnlineStore.calculate_discount(price1,percentage))

    
