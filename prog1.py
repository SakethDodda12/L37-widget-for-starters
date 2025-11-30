from tkinter import *
from datetime import date

root = Tk()
root.title('Getting started with Widgets')
root.geometry('400x300')

lbl = Label(text = "Hey There!", fg = "white",
bg= "#072f5f", height=1, width=300)

name_lbl= Label(text="Full name", bg= "#3895d3")
name_entry = Entry()

def display():
    name = name_entry.get()
    greet = "Hello " + name + "\n"
    message = "Welcome to the Applicaton!\nTodays date is: "
    text_box.delete('1.0', END)
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, str(date.today()))

text_box = Text(height=3)
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg='white')

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()