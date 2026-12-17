class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"Product(name={self.name}, price={self.price}, quantity={self.quantity})"

    def __eq__(self, other):
        return self.name == other.name

    def __lt__(self, other):
        return self.price < other.price

    def __add__(self, other):
        return self.quantity + other.quantity

product1 = Product("Laptop", 100000, 5)
product2 = Product("Mobile", 50000, 10)
product3 = Product("Laptop", 150000, 5)
product4 = Product("Printer", 10000, 5)
products = [product1, product2, product3, product4]

print("--- Numbered products ---")
for i, product in enumerate(products, start=1):
    print(f"{i}. {product}")

min_price = 20000
expensive_names = [p.name for p in products if p.price > min_price]
print(f"Products costing more than {min_price}: {expensive_names}")

sorted_products = sorted(products, key=lambda p: p.price)
print("\n--- Sorted by price ---")
for p in sorted_products:
    print(p)

print("\n--- Original order (unchanged) ---")
for p in products:
    print(p)

print("\n--- Dunder methods ---")
print(product1)                               
print("product1 == product2:", product1 == product2) 
print("product1 == product3:", product1 == product3) 
print("product1 < product2:", product1 < product2)   
print("product1 + product2:", product1 + product2)   

