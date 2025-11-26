Breakfast=("Omelette-$5 Coffee-$3 Toast-$2 ")
Starters=("Salad-$7 Soup-$6 ")
MainCourse=("Steak-$20 Pasta-$15 Fish-$18 ")
Dinners=("Chicken Burger-$16 Vegetarian Burger-$14")
Desserts=("Ice Cream-$5 Cake-$6 Pie-$4 ")
Beverages=("Soda-$3 Juice-$4 Water-$2 ")
Omlette=5
Coffee=3
Toast=2
Salad=7
Soup=6
Steak=20
Pasta=15
Fish=18
ChickenBurger=16
VegetarianBurger=14
IceCream=5
Cake=6
Pie=4
Soda=3
Juice=4
Water=2

print("Welcome to the Restaurant!")
print("Here is our menu:")
wheretogo=input("Would you like to see Breakfast, Starters, Main Course, Dinners, Desserts, or Beverages? ").strip().lower()

if wheretogo=="breakfast":
    print(Breakfast)
elif wheretogo=="starters":
    print(Starters)
elif wheretogo=="main course":
    print(MainCourse)
elif wheretogo=="dinners":
    print(Dinners)
elif wheretogo=="desserts":
    print(Desserts)
elif wheretogo=="beverages":
    print(Beverages)
else:
    print("Sorry, we don't have that section on our menu.")

whatdotheywant=input("What would you like to order from this section? ").strip().lower()
print("You have ordered:", whatdotheywant)

goback=input("Would you like to go back to the menu? (yes/no) ").strip().lower()
if goback=="yes":
    print("Here is our menu again:")
    print("Breakfast:", Breakfast)
    print("Starters:", Starters)
    print("Main Course:", MainCourse)
    print("Dinners:", Dinners)
    print("Desserts:", Desserts)
    print("Beverages:", Beverages)
else:
    print("Thank you for visiting! Have a great day!")
whatdotheywant2=input("What would you like to order from this section? ").strip().lower()
print("You have ordered:", whatdotheywant2 + whatdotheywant)
totalcost=whatdotheywant + whatdotheywant2
print("Your total cost is:", totalcost)