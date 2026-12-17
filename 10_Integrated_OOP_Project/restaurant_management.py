class Restaurant:
    total_orders = 0

    def __init__(self, name, restaurant_id):
        self.name = name
        self.restaurant_id = restaurant_id
        self.menu = []
        self.__rating = 0

    def place_order(self):
        Restaurant.total_orders += 1
        print("Order placed!")

    def display(self):
        print("\nRestaurant:", self.name)
        print("ID:", self.restaurant_id)
        print("Rating:", self.rating)

    def change_name(self, new_name):
        self.name = new_name

    @classmethod
    def show_total_orders(cls):
        print("Total orders:", cls.total_orders)

    @staticmethod
    def valid_id(restaurant_id):
        return (
            isinstance(restaurant_id, str)
            and restaurant_id.startswith("R")
            and len(restaurant_id) >= 4
        )

    @property
    def rating(self):
        return self.__rating

    @rating.setter
    def rating(self, value):
        if 0 <= value <= 5:
            self.__rating = value
        else:
            print("Invalid rating.")

    def add_food_item(self, food_item):
        self.menu.append(food_item)

    def show_menu(self):
        print(f"\n--- {self.name}'s Menu ---")

        if not self.menu:
            print("No food items.")
            return

        for item in self.menu:
            item.display()

class FoodItem:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value >= 0:
            self._price = value
        else:
            print("Invalid price.")

    def display(self):
        print(
            f"{self.name} | "
            f"${self.price:.2f} | "
            f"{self.category}"
        )

class PremiumRestaurant(Restaurant):
    def __init__(self, name, restaurant_id, delivery_fee):
        super().__init__(name, restaurant_id)
        self.delivery_fee = delivery_fee

    def display(self):
        super().display()
        print("Delivery fee:", self.delivery_fee)

class LocalRestaurant(Restaurant):
    def __init__(self, name, restaurant_id, local_food_item):
        super().__init__(name, restaurant_id)
        self.local_food_item = local_food_item

    def display(self):
        super().display()
        print("Local specialty:", self.local_food_item)

def find_expensive_items(food_items, min_price):
    return [item for item in food_items if item.price > min_price]

def category_counts(menu):
    counts = {}

    for item in menu:
        category = item.category
        counts[category] = counts.get(category, 0) + 1

    return counts

# ---------------- Objects ----------------

r1 = Restaurant("Brunos", "R1234")
r2 = Restaurant("Fuko", "R4352")
r3 = Restaurant("Alif", "A2345")
r4 = PremiumRestaurant("Nishat", "R4356", 3500)
r5 = LocalRestaurant("Karachi Naseeb", "R4790", "Biryani")

# Ratings
r1.rating = 3
r2.rating = 4
r3.rating = 3
r4.rating = 5
r5.rating = 3.5

# Food items
pizza = FoodItem("Margherita Pizza", 12.99, "Pizza")
pepperoni = FoodItem("Pepperoni Pizza", 14.99, "Pizza")
biryani = FoodItem("Biryani", 9.50, "Desi")
miso_soup = FoodItem("Miso Soup", 3.50, "Soup")
pasta = FoodItem("Truffle Pasta", 22.00, "Main Course")
cola = FoodItem("Cola", 2.00, "Drink")

# Composition
r1.add_food_item(pizza)
r1.add_food_item(pepperoni)
r1.add_food_item(cola)

r2.add_food_item(pasta)
r2.add_food_item(miso_soup)

r4.add_food_item(pasta)

r5.add_food_item(biryani)
r5.add_food_item(cola)

# Display restaurants
restaurants = [r1, r2, r3, r4, r5]

for restaurant in restaurants:
    restaurant.display()

# Display menus
for restaurant in restaurants:
    restaurant.show_menu()

# Expensive items
for restaurant in restaurants:
    expensive = find_expensive_items(restaurant.menu, 10)

    print(f"\nExpensive items at {restaurant.name}:")
    for item in expensive:
        item.display()

# Sorted menu
print("\n=== R1 Menu Sorted By Price ===")

for item in sorted(r1.menu, key=lambda x: x.price):
    item.display()

# Total menu value
total_value = sum(item.price for item in r1.menu)

print(f"\nTotal menu value: ${total_value:.2f}")

# Category counts
print("\n=== Category Counts ===")
print(category_counts(r1.menu))

# Orders
r1.place_order()
r2.place_order()
r4.place_order()
r5.place_order()

# Class method
Restaurant.show_total_orders()

# Static method
print("\n=== ID Validation ===")
print(Restaurant.valid_id("R101"))
print(Restaurant.valid_id("101"))
print(Restaurant.valid_id("R1"))

