import tkinter


window = tkinter.Tk()

window.title("Video Checker")
window.geometry("600x500")

input = tkinter.Entry(window, width=50)
input.grid(row=0, column=1, padx=60, pady=150)

button = tkinter.Button(window, text="Check Video")
button.grid(row=0, column=2, padx=0.5, pady=140)

window.mainloop()