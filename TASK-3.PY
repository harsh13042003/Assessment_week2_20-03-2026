from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.google.com")
wait = WebDriverWait(driver, 10)
search = wait.until(EC.visibility_of_element_located((By.NAME, "q")))
search.send_keys("Selenium Python")
print("Search text entered")

suggestions = wait.until(EC.visibility_of_all_elements_located(
    (By.XPATH, "//ul[@role='listbox']//li")
))
print("Suggestions:")
for s in suggestions:
    print(s.text)

if len(suggestions) > 0:
    suggestions[0].click()
    print("Suggestion clicked")
driver.quit()
print("Browser closed successfully")