# Name: Rusho Binnabi
# Date: 12/26/2026
# Project: fileExtensionChangerUI
# Contact Information: RushoBinnabi123@yahoo.com

# this script manages the UI for the fileChanger.py file.

# run this script from the folder containing the files with the extensions you want to change.

import tkinter
import fileChanger

window = tkinter.Tk()

window.title("File Changer")
window.geometry("600x500")

frame2 = tkinter.Frame(window)
frame2.place(relx=0.04)


frame = tkinter.Frame(window)
frame.place(relx=0.28)
frame.pack(pady=150)

input = tkinter.Entry(frame, width=50)
input.place(relx=0.18)
input.pack(padx=190, pady=10)

input2 = tkinter.Entry(frame, width=50)
input2.place(relx=0.18)
input2.pack(padx=190, pady=10)

button = tkinter.Button(frame, text="Convert File Type", command=fileChanger.changeFileExtension)
button.pack(padx=137, pady=10)

label = tkinter.Label(frame)
label.pack(padx=137, pady=10)

label2 = tkinter.Label(frame, text="Enter Old File Type: ")
label2.place(relx=0.10, rely=0.04)

label3 = tkinter.Label(frame, text="Enter New File Type: ")
label3.place(relx=0.10, rely=0.28)

window.mainloop()