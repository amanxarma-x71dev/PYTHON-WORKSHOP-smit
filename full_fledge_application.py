# import tkinter as tk
# import random 

# def roll_dice():
#     dice_val=random.randint(1,6)
#     label_result.config(text=f"you rolled: {dice_val}")
#     dice_label.config(text=dice_unicode[dice_val])

# #unicode for dice faces
# dice_unicode = {
#      1: "\u2680",
#      2: "\u2681",
#      3: "\u2682",
#      4: "\u2683",
#      5: "\u2684",
#      6: "\u2685"
# }

# #creating the main window of the dice roller
# root = tk.Tk()
# root.title("ROLL A DICE")
# root.geometry("300x200")

# #creating the face of the dice 
# dice_label=tk.Label(root,text="",font=("Helevetica",100))
# dice_label.pack()

# #Displaying the result text
# label_result=tk.Label(root,text="click to roll the dice ", font=("Helevetica",14))
# label_result.pack(pady=10)

# #roll button 
# dice_button=tk.Button(root,text="ROLL DICE",command= roll_dice, font=("Helevetica",12))
# dice_button.pack()

# #RUNs the GUI LOOP
# root.mainloop()



f1 = open("bulbul.txt")
f2 = open("bulbul2.txt")

f1_lines = f1.read()
f2_lines = f2.read()

index = 0

while index<len(f1_lines) and index<len(f2_lines):

 if f1_lines[index] == f2_lines[index]:
    print("ok","correct")
    break
    
else:
        print("hmm","not correct")
        index = index + 1

f1.close()
f2.close()




