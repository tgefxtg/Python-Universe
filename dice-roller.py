import random

print("\n+++++++++++++++++++")
print("|DICE ROLLING GAME|")
print("+++++++++++++++++++")

input1 = input("\n DO YOU WANT TO ROLE THE DICE : \nIF YES ENTER (Y) IF NO ENTER (N) -->  ")

if input1 == "y":
    num = random.randint(1,6), random.randint(1,6)
    print(num)

elif input1 =="n":
    print("\n|---------------------|")
    print("|THANK YOU FOR PLAYING|")
    print("|---------------------|")

else:
    print("Sorry! Invalid output")