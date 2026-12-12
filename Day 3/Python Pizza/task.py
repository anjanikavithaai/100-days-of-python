print("Welcome to Python Pizza Deliveries!")

small_pizza = 15
medium_pizza = 20
large_pizza = 25
pizza =0
pepperoni_cost = 0
extra_cheese_cost =0

pepperoni_on_small_pizza = 2
pepperoni_on_medium_or_large_pizza = 3
extra_cheese =1

size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
want_extra_cheese = input("Do you want extra cheese? Y or N: ")

if size == "S":
    pizza =small_pizza
    if pepperoni == "Y":
        pepperoni_cost = pepperoni_on_small_pizza
        if want_extra_cheese == "Y":
            extra_cheese_cost =extra_cheese
        else :
            extra_cheese_cost = 0
    if pepperoni == "N":
        pepperoni_cost = 0
        if want_extra_cheese == "Y":
            extra_cheese_cost = extra_cheese
        else :
            extra_cheese_cost = 0

elif size == "M":
    pizza =medium_pizza
    if pepperoni == "Y":
        pepperoni_cost = pepperoni_on_medium_or_large_pizza
        if want_extra_cheese == "Y":
            extra_cheese_cost = extra_cheese
        else :
            extra_cheese_cost = 0
    if pepperoni == "N":
        pepperoni_cost = 0
        if want_extra_cheese == "Y":
            extra_cheese_cost = extra_cheese
        else :
            extra_cheese_cost = 0

elif size == "L":
    pizza =large_pizza
    if pepperoni == "Y":
        pepperoni_cost = pepperoni_on_medium_or_large_pizza
        if want_extra_cheese == "Y":
            extra_cheese = extra_cheese
        else:
            extra_cheese = 0
    if pepperoni == "N":
        pepperoni_cost = 0
        if want_extra_cheese == "Y":
            extra_cheese = extra_cheese
        else:
            extra_cheese = 0



total_bill = pizza + pepperoni_cost + extra_cheese_cost
print(f"Your final bill is: ${total_bill}.")