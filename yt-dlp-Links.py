import subprocess

def readLinksFromFile(file):
    linesFromFile = open(file, "r")
    lines = linesFromFile.readlines()
    for i in lines:
        subprocess.run(f"yt-dlp -t mp4 {i}", shell=True)

textLinkFile = input(str("Please enter the filename: "))

readLinksFromFile(textLinkFile)
print("Finished!")
input("")