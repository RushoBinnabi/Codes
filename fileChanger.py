# Name: Rusho Binnabi
# Date: 5/20/2025
# Project: fileExtensionChanger
# Contact Information: RushoBinnabi123@yahoo.com

# this script changes the file extension of a folder of files based on the function parameters.

# run this script from the folder containing the files with the extensions you want to change.

import os
import fileChangerUI

def changeFileExtension():
    oldFileExtension = fileChangerUI.input.get()
    newFileExtension = fileChangerUI.input2.get()
    for file in os.listdir(os.getcwd()):
        if file.endswith(oldFileExtension):
            obj = os.path.splitext(file)[0]
            ext = os.path.splitext(file)[1]
            os.rename(obj + ext, obj + newFileExtension)