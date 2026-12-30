# Name: Rusho Binnabi
# Date: 12/29/2026
# Project: yt-dlp-Links
# Contact Information: RushoBinnabi123@yahoo.com

import subprocess

# this yt-dlp-Link.py program uses the built-in yt-dlp library in your PC to mass download videos and audios.
# it only shows errors when something can't be parsed and downloaded.
# if you do not have the library downloaded and installed, do that first: https://github.com/yt-dlp/yt-dlp


def readLinksFromFile(file): # takes a text file as the parameter.
    linesFromFile = open(file, "r")
    lines = linesFromFile.readlines()
    if options == "mp4":
        for i in lines:
            results = subprocess.run(f"yt-dlp -t mp4 {i}", shell=True, capture_output=True, text=True) # stores the output in the results variable to be used later.
            if "ERROR: " in results.stderr.splitlines():
                print(f"{lines.index(i) + 1}: {i.strip("\n")} could not be parsed.") # filters and only shows the links that had warning or errors and couldn't be parsed and downloaded.
            else:    
                continue
    elif options == "mp3":
        for i in lines:
            results = subprocess.run(f"yt-dlp -t mp3 {i}", shell=True, capture_output=True, text=True)
            if "ERROR: " in results.stderr.splitlines():
                print(f"{lines.index(i) + 1}: {i.strip("\n")} could not be parsed.")
            else:
                continue


textLinkFile = input(str("Please enter the filename: ")) # since its dealing with filenames and files as a list of strings, the input has to be only of type string.
if textLinkFile == "":
    textLinkFile = input(str("File doesn't exist. Please enter the filename again: "))
    if textLinkFile == "":
        quit() #if the user fails to enter a filename a second time, it just quits.
options = input(str("Do you want to download the files as .mp3 or .mp4 (mp3/mp4)? "))
print("-------------------------------------------")
readLinksFromFile(textLinkFile)
print("-------------------------------------------")
print("Finished!")
input("")