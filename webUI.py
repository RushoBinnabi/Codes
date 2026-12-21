import tkinter


window = tkinter.Tk()

window.title("Video Checker")
window.geometry("600x500")

frame = tkinter.Frame(window)
frame.pack(pady=127)

input = tkinter.Entry(frame, width=50)
input.pack(padx=137, pady=10)

input2 = tkinter.Entry(frame, width=50)
input2.pack(padx=137, pady=10)

button = tkinter.Button(frame, text="Check Video")
button.pack(padx=137, pady=10)

label = tkinter.Label(frame, text="Larynde[PH]")
label.pack(padx=137, pady=10)

window.mainloop()