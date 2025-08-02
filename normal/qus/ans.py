counts = dict()
total = 0
sp_found = False
sp_characters = "!@#$%^&*"

print("Enter a string:")
a = input("String: ")
words = a.split()

print("Counting...")


for ok in words:
    counts[ok] = counts.get(ok, 0) + 1
    
if ok.isdigit():
        total += int(ok) 
for char in ok:
    if char in sp_characters:
        print(f"special character found in '{ok}' : '{char}'")

print(ok, counts[ok])

if not sp_found:
    print("No special characters found.", sp_found)

print("Sum of all numbers in the string:", total)
