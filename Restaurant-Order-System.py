from abc import ABC, abstractmethod
def create_food(self, food_type):
if food_type.lower() == "pizza":
return PizzaFood()
elif food_type.lower() == "burger":
return BurgerFood()
else:
return None


# Abstract Factory: Meal Sets
class MealFactory(ABC):
@abstractmethod
def create_main_course(self):
pass


@abstractmethod
def create_drink(self):
pass


class ItalianMealFactory(MealFactory):
def create_main_course(self):
return PizzaFood()


def create_drink(self):
return "Italian Wine"


class MexicanMealFactory(MealFactory):
def create_main_course(self):
return BurgerFood()


def create_drink(self):
return "Mexican Soda"


# Main Usage
def main():
order_manager = OrderManager()


# Builder Example
pizza_builder = PizzaBuilder()
my_pizza = pizza_builder.set_dough("Thin").set_topping("Olives").build()
order_manager.add_order(my_pizza)


# Factory Method Example
food_factory = FoodFactory()
burger = food_factory.create_food("burger")
order_manager.add_order(burger)


# Abstract Factory Example: Italian Meal
italian_factory = ItalianMealFactory()
italian_meal = f"{italian_factory.create_main_course()} + {italian_factory.create_drink()}"
order_manager.add_order(italian_meal)


# Abstract Factory Example: Mexican Meal
mexican_factory = MexicanMealFactory()
mexican_meal = f"{mexican_factory.create_main_course()} + {mexican_factory.create_drink()}"
order_manager.add_order(mexican_meal)


order_manager.show_orders()


if __name__ == "__main__":
main()