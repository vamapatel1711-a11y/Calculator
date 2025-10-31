from tkinter import *

def click(event):
    global svar
    text = event.widget.cget("text")
    print(text)
    if text == "=":
        try:
            value = eval(svar.get())
            svar.set(value)
        except Exception:
            svar.set("Error")
    elif text == "C":
        svar.set("")
    else:
        svar.set(svar.get() + text)
    scanEntry.update()

root = Tk()
root.title("Calculator")
root.geometry("500x600")
root.config(bg="black")

svar = StringVar()
svar.set("")

# Entry box
scanEntry = Entry(root, textvar=svar, font="lucida 35 bold", bg="lightgray", justify=RIGHT)
scanEntry.pack(fill=X, pady=10, padx=10)

# Frame for buttons
f = Frame(root, bg="black")
f.pack()

# Button text layout
buttons = [
    ["9", "8", "7", "/"],
    ["6", "5", "4", "*"],
    ["3", "2", "1", "-"],
    ["0", ".", "=", "+"],
    ["C"]
]

# Create grid buttons (same size)
for r in range(len(buttons)):
    for c in range(len(buttons[r])):
        b = Button(
            f, text=buttons[r][c],
            font="lucida 25 bold",
            width=4, height=1,
            bg="white", relief=RAISED
        )
        b.grid(row=r, column=c, padx=10, pady=10)
        b.bind("<Button-1>", click)

root.mainloop()
