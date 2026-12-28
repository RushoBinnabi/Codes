import subprocess

def readLinksFromFile(file):
    linesFromFile = open(file, "r")
    lines = linesFromFile.readlines()
    if options == "mp4":
        for i in lines:
            results = subprocess.run(f"yt-dlp -t mp4 {i}", shell=True, capture_output=True, text=True)
    elif options == "mp3":
        for i in lines:
            results = subprocess.run(f"yt-dlp -t mp3 {i}", shell=True, capture_output=True, text=True)
    for warning in results.stderr.splitlines():
        if "WARNING: " in warning:
            continue
        else:
            print(warning)

textLinkFile = input(str("Please enter the filename: "))
if textLinkFile == "":
    textLinkFile = input(str("File doesn't exist. Please enter the filename again: "))
    if textLinkFile == "":
        quit()
options = input(str("Do you want to download the files as .mp3 or .mp4 (mp3/mp4)? "))
readLinksFromFile(textLinkFile)

print()
print("Finished!")
input("")