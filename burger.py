from food_item import FoodItem


class Burger(FoodItem):

    def __init__(self, item_id, name, price, description, sizes, default_size, patties):
        super().__init__(item_id, name, price, description, sizes, default_size)

        self.patties = patties
        self.selected_patty = None
