import tkinter

window = tkinter.Tk()
window.title("yt-dlp Link Parser")
window.geometry("600x500")

frame = tkinter.Frame(window)
frame.place(relx=0.9)
frame.pack(pady=85)

filePrompt = tkinter.Label(window, text="Enter File Name: ")
filePrompt.place(relx=0.25, rely=0.335)

fileEntry = tkinter.Entry(window, width=38)
fileEntry.place(relx=0.445, rely=0.335)

confirmationButton = tkinter.Button(window, text="Parse", width=20)
confirmationButton.place(relx=0.400, rely=0.415)


window.mainloop()