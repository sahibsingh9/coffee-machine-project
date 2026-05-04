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
    "money": 0
}


def order_coffee():
    more_coffee = True
    while more_coffee == True:
        coffee_type = input("What would you like? (espresso/latte/cappuccino): ").lower()
        

        if coffee_type == "off":
            print("Turning off the machine. Goodbye!")
            return

        if coffee_type == "report":
            print(f"Water: {resources['water']}ml")
            print(f"Milk: {resources['milk']}ml")
            print(f"Coffee: {resources['coffee']}g")
            print(f"Money: ${resources['money']}")
            continue
        
        ingredients = MENU[coffee_type]["ingredients"]
        cost = MENU[coffee_type]["cost"]

        for item in ingredients:
            remaining_resources = resources[item] - ingredients[item]
            if remaining_resources < 0:
                print(f"Sorry, there is not enough {item}.")
                return

        payment = (
            float(input("Please insert coins. quarters: ")) * 0.25 +
            float(input("dimes: ")) * 0.10 +
            float(input("nickels: ")) * 0.05 +
            float(input("pennies: ")) * 0.01
        )

        if payment < cost:
            print("Sorry, that's not enough money. Money refunded.")
            continue
        
        change = round(payment - cost, 2)
        if payment > 0:
            print(f"Here is ${change} in change.")


        resources["money"] += cost

        for item in ingredients:
            resources[item] -= ingredients[item]

        print(f"Here is your {coffee_type}. Enjoy!!!!!")

order_coffee()
    


    
    

    
    
   



