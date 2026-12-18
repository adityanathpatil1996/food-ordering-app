from burger import Burger
from pizza import Pizza
from beverage import Beverage

from size import Size
from patty import Patty
from crust import Crust


small = Size("Small", 1.0)
medium = Size("Medium", 1.5)
large = Size("Large", 2.0)


chicken = Patty("Chicken", 10)
vegetable = Patty("Vegetable", 0)
paneer = Patty("Paneer", 5)


thin = Crust("Thin Crust", 0)
thick = Crust("Thick Crust", 5)
cheese_burst = Crust("Cheese Burst", 10)


food_items = [


    Burger(
        1, "Cheese Burger", 12, "Burger with cheese",
        [small, medium, large], medium, [chicken, vegetable, paneer]
    ),

    Burger(
        2, "Veg Burger", 10, "Classic vegetable burger",
        [small, large], small, [vegetable, paneer]
    ),

    Burger(
        3, "Chicken Burger", 15, "Burger with chicken patty",
        [small, medium, large], medium, [chicken]
    ),




    Pizza(
        4, "Margherita", 12, "Classic cheese pizza",
        [small, medium, large], medium, [thin, thick, cheese_burst]
    ),

    Pizza(
        5, "Farmhouse Pizza", 8, "Pizza with assorted vegetables",
        [small, medium, large], medium, [thin, thick]
    ),

    Pizza(
        6, "Paneer Pizza", 10, "Pizza topped with paneer",
        [medium, large], medium, [thin, cheese_burst]
    ),




    Beverage(
        7, "Coca Cola", 3, "Chilled soft drink",
        [small, medium, large], medium
    ),

    Beverage(
        8, "Lemonade", 2, "Fresh lemon drink",
        [small, medium], small
    ),

    Beverage(
        9, "Cold Coffee", 4, "Chilled coffee with milk",
        [small, medium, large], medium
    )
]


def display_menu():

    for item in food_items:

        print(f"\nID: {item.item_id}")
        print(f"Name: {item.name}")
        print(f"Description: {item.description}")
        print(f"Base Price: ${item.price}")

        print("Available Sizes:")
        for size in item.sizes:
            print(f"  {size.name} - ${size.price_multiplier * item.price}")

        if isinstance(item, Burger):
            print("Available Patties:")
            for patty in item.patties:
                print(f"  {patty.name} (+${patty.additional_price})")

        elif isinstance(item, Pizza):
            print("Available Crusts:")
            for crust in item.crusts:
                print(f"  {crust.name} (+${crust.additional_price})")

        print("-" * 35)
