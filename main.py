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


def order_coffee():
    coffee_type = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if coffee_type in MENU:
        payment = (
        float(input("Please insert coins. quarters: ")) * 0.25 +
        float(input("dimes: ")) * 0.10 +
        float(input("nickels: ")) * 0.05 +
        float(input("pennies: ")) * 0.01
        )
    if coffee_type == "off":
        print("Turning off the machine. Goodbye!")
        return

order_coffee()

