#Login app
from tkinter import *
root = Tk()
root.title("Login App")
root.geometry("400x400")
frame = Frame(master = root, height = 200, width = 360, bg = "#d0efff")
lbl1 = Label(frame,text = "full name", bg = "#d895D3", fg = "white", width = 12)
lbl2 = Label(frame,text = "Email ID", bg = "#d895D3", fg = "white", width = 12)
lbl3 = Label(frame,text 
= "Enter Password", bg = "#d895D3", fg = "white", width = 12)
Name_Entry = Entry(frame)
Email_Entry = Entry(frame)
Pass_Entry = Entry(frame, show = "*")
def display():
    Name = Name_Entry.get()
    Greet = "Hey " + Name
    Message = "\nCongratiolation for your new account"
    textbox.insert(END,Greet)
    textbox.insert(END,Message)
textbox = Text(bg = "#BEBEBE", fg = "black")
btn = Button(text = "Create Account", command = display, bg = "red")
frame.place(x = 20, y = 0)
lbl1.place(x = 20, y = 20)
Name_Entry.place(x = 150, y = 20)
lbl2.place(x = 20, y = 80)
Email_Entry.place(x = 150, y = 80)
lbl3.place(x = 20, y = 140)
Pass_Entry.place(x = 150, y = 140)
btn.place(x = 130, y = 210)
textbox.place(y = 250)
root.mainloop()