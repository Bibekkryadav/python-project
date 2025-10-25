import random

x=int(input("How many times you want to roll the dice:"))
count=0

while count< x:

 choice=input("Roll a dice in (y/n):").lower()

 if choice=="y":
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    print(f'({dice1}, {dice2})')
    count+=1
 elif choice == 'n':
    print("thank you")
    
    break
 else:
    print("invalid number")
print(count)    


