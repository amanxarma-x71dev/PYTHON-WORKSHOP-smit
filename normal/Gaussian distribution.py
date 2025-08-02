#Example : normal / gaussian distribution 

import numpy 
from numpy import random 
import matplotlib.pyplot as plt 
import seaborn as sns 

#generate a normal distribution of size 1 x 1000
# x= random.normal(size = 1000)
# x = random.normal(size=(2,3))
# x= random.normal(loc=1,scale=2,size=(2,3))
# print(x)
# sns.distplot(random.normal(size=1000),hist=False)
# plt.show()

#Example : binomial distribution

# from numpy import random 
# x = random.binomial(n=10,p=0.5,size=1000)
# print(x)

#visualization of bionomal distribution 

# from numpy import random 
# import matplotlib.pyplot as plt 
# import seaborn as sns 
# sns.distplot(random.binomial(n=10,p=0.5, size = 1000), hist= True , kde= False)
# plt.show() 

# import pandas as pd
# print(pd.__version__)
# mydataset = {
#     'cars': ["BMW","volvo","Ford"],
#     'passing':[3,7,2]
#     }
# mycar=pd.DataFrame(mydataset)
# print(mycar)

# create a simple panda series from dictionary:

# import pandas as pd 
# calories = {'day1': 420, 'day2': 380, "day3" : 390}
# # mycar = pd.Series(calories)
# print(mycar)

#Read CSV file from URL

# import pandas as pd 
# #url ="https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv"
# url = "https://raw.githubusercontent.com/vizydrop/data-samples/master/flowers.csv"
# df = pd.read_csv(url)
# print(df)

#COunting pattern

# counts = dict()
# print('enter a line of text:')
# line = input('')
# words = line.split()
# print('words:', words)

# print('Counting...')
# for word in words :
#     counts[word]=counts.get(word,0)+ 1
#     print('counts',counts)


# counts = dict()
# total = 0
# special_found = False

# print("Enter a string:")
# line = input("String: ")
# words = line.split()

# print("\nWords in the string:")
# print("Counting...\n")

# special_characters = "!@#$%^&*"

# for word in words:
#     counts[word] = counts.get(word, 0) + 1
    
#     if word.isdigit():
#         total += int(word) # if pure integer convert it to an integer and add to total.



#     # Nested loop to check for special characters
#     for char in word: #loops through each char of the word
#         if char in special_characters:
#             print(f"Special character found in '{word}': '{char}'") #It prints a message showing the word and the special character found
#             special_found = True

#     print(word, counts[word])

# if not special_found:
#     print("\nNo special characters found.")

# print("\nCounting complete")
# print("Sum of all numbers in the string:", total)


counts = dict()
print('enter a line of text: ')
line= input('')
words=line.split()
print('word: ',words)

print('counting...')
for word in words:
    counts[word]=counts.get(word,0)+1
print('counts',counts)
concat_num=''
add = 0
for word in words: 
    try: 
        num = int(word)
        add = add + int(word)
        concat_num+=word
    except: 
        pass
print('concatination of the numbers: ',concat_num)
print('additions of the numbers' ,add)

special_chars = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')']
special_found = False

for word in words:
    if word in special_chars:
        special_found = True
        break

if special_found:
    print(" The special characters are present.")
else:
    print("Special characters are not present.")