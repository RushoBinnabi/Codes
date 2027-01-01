import tkinter

window = tkinter.Tk()
window.title("yt-dlp Link Parser")
window.geometry("600x500")

frame = tkinter.Frame(window)
frame.place(relx=0.8)
frame.pack(pady=85)

filePrompt = tkinter.Label(window, text="Enter File Name: ")
filePrompt.place(relx=0.26, rely=0.330)

fileEntry = tkinter.Entry(window, width=35)
fileEntry.place(relx=0.443, rely=0.335)

confirmationButton = tkinter.Button(window, text="Parse", width=20)
confirmationButton.place(relx=0.400, rely=0.415)


window.mainloop()