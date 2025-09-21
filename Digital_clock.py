import tkinter as tk
from time import strftime
root = tk.Tk()
root.title("Digital Clock")
def time():
    a = strftime("%H:%M:%S  %p\n %D")
    Label.config(text=a)
    Label.after(1000,time)
Label = tk.Label(root, font=("Areil",50, "bold" ) , background="black",foreground="white")
Label.pack(anchor="center")
time()
root.mainloop()