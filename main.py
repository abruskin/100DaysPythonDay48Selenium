from  selenium import webdriver
from selenium.webdriver.common.by import By
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
# driver.get("https://www.python.org")
#
# events_button= driver.find_element(By.PARTIAL_LINK_TEXT, "Events")
# events_button.click()
#
# if driver.current_url == "https://www.python.org/events/":
#     print("made it!")
# else:
#     print("did not make it")
#
# events = []
# for event in driver.find_elements(By.XPATH, "//*[contains(text(),'Upcoming Events')]/following-sibling::ul/li"):
#     date = event.find_element(By.XPATH, "//time").text
#     event_name =event.find_element(By.CLASS_NAME, "event-title").text
#     item = {"date":date, "event name": event_name}
#     print(item)
#     events.append(item)
# print(events)

# driver.get("https://secure-retreat-92358.herokuapp.com/")
# fname = driver.find_element(By.NAME, "fName")
# lname = driver.find_element(By.NAME, "lName")
# email = driver.find_element(By.NAME, "email")
# button = driver.find_element(By.XPATH, "//button")
#
# fname.send_keys("amanda")
# lname.send_keys("ruskin")
# email.send_keys("ruskin.amanda@gmail.com")
# button.click()
#
# driver.quit()

driver.get("https://orteil.dashnet.org/experiments/cookie/")
time_to_buy = time.time() + 15
stop_time = time.time() + 60 * 5

cookie = driver.find_element(By.ID, "cookie")

upgrades_id = ["buyTime machine", "buyPortal", "buyAlchemy lab", "buyShipment", "buyMine", "buyFactory", "buyGrandma", "buyCursor"]
game_is_on = True
def click_cookies():
    for n in range(0,100):
        cookie.click()
while game_is_on:
    click_cookies()

    for upgrade_id in upgrades_id:
        try:
            driver.find_element(By.ID, upgrade_id).click()
        except:
            continue




    if time.time() > stop_time:
        game_is_on=False

cps = driver.find_element(By.ID, "cps").text
print(cps)

driver.quit()







