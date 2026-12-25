# Name: Rusho Binnabi
# Date: 12/23/2026
# Project: Web Video Checker
# Contact Information: RushoBinnabi123@yahoo.com

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import webUI

# this web.py file uses the webUI.py file to check links from the embedded videos and checks to see if they are the same.

driver = ""
videoLinkElement = ""
newVideoLinkElement = ""

# this getVideo() function gets the links from the embedded videos and checks to see if they are the same.

def getVideo():
    global driver
    driver = webdriver.Firefox()
    driver.get(webUI.input.get())
    videoLinkElement = driver.find_element(By.CLASS_NAME, "site-body-center-column").get_attribute("href")
    time.sleep(10)
    driver.execute_script("window.open("");")
    driver.switch_to.window(driver.window_handles[1])
    driver.get(webUI.input2.get())
    time.sleep(15)
    newVideoLinkElement = driver.find_element(By.CLASS_NAME, "external-link").get_attribute("href")
    print()
    webUI.label.config(text=f"Is the new video on the site? =>  + {(videoLinkElement == newVideoLinkElement)}")
    driver.quit()