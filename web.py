from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import webUI

driver = ""
videoLinkElement = ""
newVideoLinkElement = ""

def getVideo():
    global driver
    if driver != "Chrome":
        driver = webdriver.Chrome()
    elif driver != "Firefox":
        driver = webdriver.Firefox()
    driver.get(webUI.input.get())
    videoLinkElement = driver.find_element(By.CLASS_NAME, "site-body-center-column").get_attribute("href")
    driver.execute_script("window.open("");")
    driver.switch_to.window(driver.window_handles[1])
    driver.get(webUI.input2.get())
    time.sleep(30)
    newVideoLinkElement = driver.find_element(By.CLASS_NAME, "style-scope ytd-player").get_attribute("href")
    print()
    webUI.label.config(text=f"Is the new video on the site? =>  + {(videoLinkElement == newVideoLinkElement)}")
    driver.quit()