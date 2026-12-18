from food_item import FoodItem


class Pizza(FoodItem):

    def __init__(self, item_id, name, price, description, sizes, default_size, crusts):
        super().__init__(item_id, name, price, description, sizes, default_size)

        self.crusts = crusts
        self.selected_crust = None
