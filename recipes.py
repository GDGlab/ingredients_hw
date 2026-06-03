class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = float(value)

    def __str__(self):
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self):
        return f'{self.__class__.__name__}({self.name!r}, {self.quantity}, {self.unit!r})'

    def __eq__(self, other):
        if not isinstance(other, Ingredient):
            return False
        return self.name == other.name and self.unit == other.unit


class Recipe:
    def __init__(self, title: str, ingredients: list):
        self.title = title
        self.ingredients = ingredients

    def add_ingredient(self, ingredient: Ingredient):
        for ing in self.ingredients:
            if ing == ingredient:
                ing.quantity += ingredient.quantity
                return
        self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio):
        if isinstance(ratio, (int, float)):
            if ratio > 0:
                return True
        return False

    def scale(self, ratio: float):
        if not self.is_valid_ratio(ratio):
            raise ValueError("Некорректный формат ввода ratio")
        new_ingredients = []
        for ing in self.ingredients:
            new_ingredients.append(Ingredient(
                ing.name, ing.quantity * ratio, ing.unit))
        return Recipe(self.title, new_ingredients)

    def __len__(self):
        return len(self.ingredients)

    def __str__(self):
        return f"Рецепт: {self.title}, Cостав: {", ".join(str(x) for x in self.ingredients)}"


class ShoppingList:
    def __init__(self):
        self._items = []

    def add_recipe(self, recipe: Recipe, portions: float):
        if portions <= 0:
            raise ValueError("Количество порций должно быть положительным")
        scaled = recipe.scale(portions)
        for ing in scaled.ingredients:
            self._items.append((ing, scaled.title))

    def remove_recipe(self, title: str):
        self._items = [item for item in self._items if item[1] != title]

    def get_list(self):
        d = {}
        ing_list = []
        for tup in self._items:
            if (tup[0].name, tup[0].unit) not in d.keys():
                d[(tup[0].name, tup[0].unit)] = tup[0].quantity
            else:
                d[(tup[0].name, tup[0].unit)] += tup[0].quantity
        for key, value in d.items():
            ing_list.append(Ingredient(key[0], value, key[1]))
        ing_list.sort(key=lambda i: i.name)
        return ing_list

    def __add__(self, other: ShoppingList):
        combined = ShoppingList()
        combined._items = self._items + other._items
        return combined


class DietaryRecipe(Recipe):
    def __init__(self, title, diet_type, ingredients=None):
        super().__init__(title, ingredients if ingredients is not None else [])
        self.diet_type = diet_type

    def scale(self, ratio: float):
        newie = super().scale(ratio)
        return DietaryRecipe(self.title, self.diet_type, newie.ingredients)

    def __str__(self):
        return f"[{self.diet_type}] {super().__str__()}"


d = DietaryRecipe("Пицца", "веган", [Ingredient("Сыр", 100, "г")])
print(d)
# [веган] Рецепт: Пицца, состав: Сыр: 100.0 г
