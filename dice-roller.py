import random

print("\n+--------------------------+")
print("|WELCOME TO DICE ROLLER GAME|")
print("+--------------------------+")

print("\n+----------------------------------+")
print("|1| IF YOUR ANSWER IS YES ENTER (y)|")
print("------------------------------------")
print("|2| IF THE ANSWER IS NO ENTER (n)  |")
print("------------------------------------")
print("|3|       TO EXIT ENTER (x)        |")
print("+----------------------------------+")

input1 = input("Do you want to role the dice(y/n): ").lower()

if input1 == "y":
    num = random.randint(1,6), random.randint(1,6)
    print(num)
elif input1 == "n":
    print("DICE IS NOT READY TO ROLE")
elif input1 == "x":
    print("THANK YOU!")
else:
    print("Invalid Ouput!")