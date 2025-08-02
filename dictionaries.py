#Python Dictionaries

purse = dict()
purse['money'] =12
purse['candy']= 3
purse['cardomom']=2

print(purse)

purse['candy']= purse['candy'] + 2 
print(purse)

#now list 

page = list()
page.append (21)
page.append(176)
print(page)

page[0]= 55
print(page)

#opening a file 

handle = open('bulbul.txt')
print(handle)
for paa in handle :
 print(paa)

 # searching through a file 

 fhand = open ('bulbul.txt')
 for line in fhand :
   if line.startswith ('From: '):
     print(line)