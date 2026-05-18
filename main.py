from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
money_machine=MoneyMachine()
coffee_maker=CoffeeMaker()

def coffee_machine():
    should_continue=True
    while should_continue:
        order=input(f"What would you like? ({menu.get_items()}): ").lower()
        if order=="off":
            should_continue=False
        elif order=="report":
            coffee_maker.report()
            money_machine.report()
        else:
            menu_item = menu.find_drink(order)
            if coffee_maker.is_resource_sufficient(menu_item):
                if money_machine.make_payment(menu_item.cost):
                    coffee_maker.make_coffee(menu_item)


coffee_machine()