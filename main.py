from tkinter import *


window = Tk()
window.minsize(height=200, width=100)
window.config(padx=20,pady=20)
window.config(bg="white")

uyarı_label = Label(text="")


kilo_label = Label(text="Enter Your Weight(kg)")
kilo_label.config(bg="white",fg="black")
kilo_label.grid(column=3,row=1)
kilo_entry = Entry(width=10)
kilo_entry.config(bg="white",fg="black")
kilo_entry.grid(row=2 ,column=3, padx=10,pady=10)

boy_label = Label(text="Enter Your Height(cm)")
boy_label.config(bg="white",fg="black")
boy_label.grid(column=3,row=4)
boy_entry = Entry(width=10)
boy_entry.config(bg="white",fg="black")
boy_entry.grid(row=5 ,column=3, padx=10,pady=10)

def converter():
    print("button clicked")
    print(boy_entry.get(),("cm boy"))
    print(kilo_entry.get(),("kg kilo"))
    if boy_entry.get() == "" or kilo_entry.get() == "" :
       print("lütfen kutucukları doldurunuz")
    


button = Button(text="Calculate",command=converter)
button.config(bg="white",fg="black")
button.grid(row=6,column=3)

mainloop()
