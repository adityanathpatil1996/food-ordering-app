class FoodItem:

    def __init__(self, item_id, name, price, description, sizes, default_size):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.description = description
        self.sizes = sizes
        self.selected_size = default_size
