class Product:
    def __init__(self,name, price, stock):
        self.name=name
        self.__price=price
        self.__stock=stock
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self,value):
        if value > 0:
            self.__price = value
            print("Price of product is: ",self.__price)
        else:
            print("Invalid value entered!")
    @property
    def stock(self):
        return self.__stock
    @stock.setter
    def stock(self,value):
        if value >=0:
            self.__stock = value
            print("Stock is: ",self.__stock)
        else:
            print("Invalid value entered!")
    def sell(self,amount):
        if amount > 0:
            if amount<=self.__stock:
                self.__stock-=amount
            else:
                print("invalis data entered!")
        else:
            print("Invalid amount is entered! Retry.")
    def display(self):
        print("The name of product is: ",self.name)
        print("The price of product is: ",self.__price)
        print("The stock of product is: ",self.__stock)
item1=Product("Laptop",120000,10)
item2=Product("Mouse",2500,20)
item1.display()
item2.display()
item1.sell(3)
item2.sell(25)
item1.price = 125000
item2.price = -500
item2.stock = -10
item1.display()
item2.display()
print(item1.price)
print(item2.stock)


