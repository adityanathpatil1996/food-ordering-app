
from menu import food_items
from burger import Burger
from pizza import Pizza


class Order:

    def __init__(self):
        self.items = []

    def add_item(self, item, size, patty=None, crust=None):
        self.items.append({
            "item": item,
            "size": size,
            "patty": patty,
            "crust": crust
        })

    def select_patty(self, item, size):

        print("\nAvailable Patties:")

        for patty in item.patties:
            additional_price = patty.additional_price * size.price_multiplier

            print(f"{patty.name} (+${additional_price:.2f})")

        choice = input("Choose patty (press Enter to skip): ").strip().lower()

        if not choice:
            return None

        for patty in item.patties:
            if patty.name.lower() == choice:
                return patty

        print("Invalid patty selection!")
        return self.select_patty(item, size)

    def select_crust(self, item, size):

        print("\nAvailable Crusts:")

        for crust in item.crusts:
            additional_price = crust.additional_price * size.price_multiplier

            print(f"{crust.name} (+${additional_price:.2f})")

        choice = input("Choose crust (press Enter to skip): ").strip().lower()

        if not choice:
            return None

        for crust in item.crusts:
            if crust.name.lower() == choice:
                return crust

        print("Invalid crust selection!")
        return self.select_crust(item, size)

    def select_size(self, item):

        print("\nAvailable Sizes:")

        for size in item.sizes:
            print(f"{size.name} - ${size.price_multiplier * item.price}")

        choice = input(
            f"Choose size (default: {item.selected_size.name}): "
        ).strip().lower()

        if not choice:
            return item.selected_size

        for size in item.sizes:
            if size.name.lower() == choice:
                return size

        print("Invalid size selection!")
        return self.select_size(item)

    def select_item(self):

        item_id = int(input("Enter Food Item ID: "))

        for item in food_items:
            if item.item_id == item_id:

                size = self.select_size(item)

                patty = None
                crust = None

                if isinstance(item, Burger):
                    patty = self.select_patty(item, size)

                elif isinstance(item, Pizza):
                    crust = self.select_crust(item, size)

                self.add_item(item, size, patty, crust)

                print(f"{item.name} ({size.name}) added to your order!")
                return

        print("Invalid Food Item ID!")

    def start_order(self):

        while True:

            self.select_item()

            choice = input("Add another item? (y/n): ").strip().lower()

            if choice != "y":
                break

    def calculate_item_price(self, order_item):

        item = order_item["item"]
        size = order_item["size"]
        patty = order_item["patty"]
        crust = order_item["crust"]

        additional_price = 0

        if patty:
            additional_price = patty.additional_price

        elif crust:
            additional_price = crust.additional_price

        total_price = (item.price + additional_price) * size.price_multiplier

        return total_price

    def calculate_total(self):

        total = 0

        for order_item in self.items:
            total += self.calculate_item_price(order_item)

        return total
