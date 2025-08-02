#special block of code 
# def : declaring a function 
# eg : def abc(arguments )

# 1. no return (fun that will not return )
# 2. return (will return )

# fun declaration :def abc (int a , int b )
# fun defination :ab (2,3)

def say_hi():
    print('hello')

say_hi() #calling the function 

def add(a,b):
    return a + b 

result = add(5,3)
print('the sum is :',result)

# #fun with a default parameter

def greet (name='ali'):
    print('hello,'+ name + '!')

greet ()
greet('aman')

def greet(name):
 print('hello',+ name+ '!')

 greet('seetal')

def is_even (number):
    if number % 2 == 0 :
        return True
    else :
        return False 
    
print(is_even(4))
print(is_even(7))
print(is_even(3.4))

def find_max(a,b,c,d,e):
    return max(a,b,c,d,e)

print(find_max(10,25,15,30,24))

import random

def guess_the_number():
    number = random.randint(1,10)
    guess = int(input('guess a number between 1 and 10:'))

    if guess == number:
        print('correct ! you guessedd it ! sahi khel gai guru')
    else :
        print(f"wrong ! the number was {number} kuch sikho thora")

guess_the_number()



import random

def roll_dice():
    
    input('Press enter to roll dice..."')
    dice = random.randit(1,6)
    print(f'you rolled a {dice}')
  
roll_dice()

import random

def roll_dice():
    return random.randint(1,6)

while True:
    input('press enter to roll the dice ')
    print('you rolled:',roll_dice())
    again = input('roll again? (y/n)')
    if again.lower() !="y":
        break 

