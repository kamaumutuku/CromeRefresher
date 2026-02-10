from selenium import webdriver
import time

# Configuration
url = "https://www.theblackpearl.site/shop"
interval = 5 * 60  # 5 minutes

# Initialize the driver (This opens the browser window)
# Note: This works automatically with modern Chrome/Edge/Firefox
driver = webdriver.Chrome() 

print(f"Starting script. Monitoring {url} every 5 minutes.")

try:
    # Load the page for the first time
    driver.get(url)
    
    while True:
        time.sleep(interval)
        driver.refresh()
        print(f"Refreshed at {time.strftime('%H:%M:%S')}")
        
except KeyboardInterrupt:
    print("Script stopped.")
finally:
    # Optional: closes the browser when you stop the script
    driver.quit()
