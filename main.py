from menu import display_menu
from order import Order


def main():

    display_menu()

    order = Order()
    order.start_order()

    print("\n========== YOUR BILL ==========")

    for order_item in order.items:

        item = order_item["item"]
        size = order_item["size"]

        price = order.calculate_item_price(order_item)

        print(f"{item.name} ({size.name}) - ${price:.2f}")

    print("--------------------------------")

    print(f"Total: ${order.calculate_total():.2f}")

    print("================================")


if __name__ == "__main__":
    main()
