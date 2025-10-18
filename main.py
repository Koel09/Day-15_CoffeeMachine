MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


# def check_resources(drink):
#     """Checks if available resources is sufficient to make the drink"""
#     available_water = resources["water"]
#     available_coffee = resources["coffee"]
#     available_milk = resources["milk"]
#
#     required_water = MENU[drink]["ingredients"]["water"]
#     required_coffee = MENU[drink]["ingredients"]["coffee"]
#     try:
#         required_milk = MENU[drink]["ingredients"]["milk"]
#     except KeyError:
#         required_milk = 0
#
#     if available_water >= required_water and available_coffee >= required_coffee and available_milk >= required_milk:
#         return "sufficient"
#     elif available_water < required_water:
#         return "Sorry there is not enough water"
#     elif available_coffee < required_coffee:
#         return "Sorry there is not enough coffee"
#     elif available_milk < required_milk:
#         return "Sorry there is not enough milk"
#     else:
#         return None

def check_resources(ingredients):
    for item in ingredients:
        if ingredients[item] >= resources[item]:
            return f"Sorry there is not enough {item}"
        else:
            return "sufficient"
    return None


def process_coins():
    """Calculate monetary value for the coins inserted"""
    print("Please insert coins")
    quarters = int(input("How many quarters?\n"))
    dimes = int(input("How many dimes?\n"))
    nickles = int(input("How many nickles?\n"))
    pennies = int(input("How many pennies?\n"))
    return (quarters * 0.25) + (dimes * 0.10) + (nickles * 0.05) + (pennies * 0.01)



def make_coffee(drink):
    """Deducts amount required for making the drink from available resources"""
    resources["water"] -= MENU[drink]["ingredients"]["water"]
    resources["coffee"] -= MENU[drink]["ingredients"]["coffee"]
    try:
        resources["milk"] -= MENU[drink]["ingredients"]["milk"]
    except KeyError:
        resources["milk"] -= 0

    return f"Here is your {drink}☕️. Enjoy!"



coffee_machine_on = True
resources["money"] = 0

while coffee_machine_on:

    # TODO prompt for user input (expresso, latte, cappuccino, report)
    user_drink = input("What would you like to have? (espresso/latte/cappuccino)\n").lower()

    # TODO generate report of remaining resources and print
    if user_drink == "report":
        print(f"Water: {resources["water"]}ml\nMilk: {resources["milk"]}ml\nCoffee: {resources["coffee"]}g\nMoney: ${resources["money"]}")

    # TODO Turn off coffee machine when maintainers use word OFF
    elif user_drink == "off":
        coffee_machine_on = False

    # TODO check to see if there is sufficient resources
    else:
        choice = MENU[user_drink]
        is_sufficient_resource = check_resources(choice["ingredients"])
        if is_sufficient_resource == "sufficient":
            # TODO prompt for user to insert coins and calculate total money available
            user_money = process_coins()

            # TODO check to see if user has sufficient money to buy the desired drink and make a drink
            drink_cost = MENU[user_drink]["cost"]
            if user_money >= drink_cost:
                resources["money"] += drink_cost
                if user_money > drink_cost:
                    print(f"Here is your ${round(user_money - drink_cost, 2)} in change")
                print(make_coffee(user_drink))
            else:
                print(f"Not enough money to buy {user_drink}. Money refunded.")

        else:
            print(is_sufficient_resource)
            coffee_machine_on = False


