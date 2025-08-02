#strings chapter 6

str1 = "hello"
str2 = 'hello'
str3 = "'hello'"

str1 = '234'
str3 = str1 + '1'
print (str3)

#reading and converting 

apple = int (input (' enter the name :'))
x = apple - 10 
print ( x)

#looking inside strings


# square bracket required [ ]

fruit = 'banana'
letter = fruit [0]
print ( letter)

abc = 'mango'
print(abc[10])   #this is an error code

# question - python memory allocation / array index 0
# prepare a ppt for the above .

fruit ='banana'
print(len(fruit))

fruit = 'banana' 
index = 0 
while index < len (fruit):
    letter = fruit[index]
    break 

print (letter)
 
fruit = 'banana'
index = 0 
while index < len (fruit) :
    letter = fruit[index]
    print(letter)
    index = index + 1 
    
word = 'banana'
count = 0 
for letter in word :
    if count == 'a':
        print(count)
        count = count + 1

# Slicing strings 

s = 'monty python'
print ( s[0:4])

fruit ='banana'
'o' in fruit 

a=50 
b= 20 

print(a==b)

stuff =' hello world'
print (type (stuff))
print (dir(stuff))

