# Name: Rusho Binnabi
# Date: 12/23/2026
# Project: Web Video Checker
# Contact Information: RushoBinnabi123@yahoo.com

import tkinter
import web

# this webUI.py file displays the UI designed for the web.py file.

window = tkinter.Tk()

window.title("Video Checker")
window.geometry("600x500")

frame2 = tkinter.Frame(window)
frame2.place(relx=0.04)

radioButton1 = tkinter.Radiobutton(frame2, text="Chrome")
radioButton1.place(relx=0.18)
radioButton1.pack(padx=190, pady=50)

radioButton2 = tkinter.Radiobutton(frame2, text="Firefox")
radioButton2.place(relx=0.18)
radioButton2.pack(padx=190)


frame = tkinter.Frame(window)
frame.place(relx=0.28)
frame.pack(pady=150)

input = tkinter.Entry(frame, width=50)
input.place(relx=0.18)
input.pack(padx=190, pady=10)

input2 = tkinter.Entry(frame, width=50)
input2.place(relx=0.18)
input2.pack(padx=190, pady=10)

button = tkinter.Button(frame, text="Check Video", command=web.getVideo)
button.pack(padx=137, pady=10)

label = tkinter.Label(frame)
label.pack(padx=137, pady=10)

label2 = tkinter.Label(frame, text="Enter Old Video Link: ")
label2.place(relx=0.10, rely=0.04)

label3 = tkinter.Label(frame, text="Enter New Video Link: ")
label3.place(relx=0.10, rely=0.28)

window.mainloop()