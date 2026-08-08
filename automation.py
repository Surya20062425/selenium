"""
Web Automation and Data Extraction using Selenium WebDriver
Demonstrates: Locators, Navigation, Interactions, and Extraction.
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# Note: Selenium 4.6+ automatically manages ChromeDriver. 
# Just ensure you have Google Chrome installed on your machine.

def setup_driver():
    """Initialize and maximize the Chrome browser."""
    print("[*] Launching Chrome browser...")
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver

def automate_google(driver):
    """Navigate to Google, test locators, perform a search, and extract results."""
    print("\n[*] Navigating to Google...")
    driver.get("https://www.google.com")
    time.sleep(2) # Explicit wait for page load
    
    # 1. Using By.LINK_TEXT to locate an element
    print("[*] Locating 'Gmail' link using By.LINK_TEXT...")
    try:
        gmail_link = driver.find_element(By.LINK_TEXT, "Gmail")
        print(f"    -> Found link: {gmail_link.text}")
    except Exception:
        print("    -> Gmail link not found (might be a regional variation).")
    
    # 2. Using By.NAME to locate the search bar
    print("[*] Locating search bar using By.NAME...")
    search_box = driver.find_element(By.NAME, "q")
    
    # 3. Using send_keys() to type a search query
    search_query = "Selenium Python automation"
    print(f"[*] Typing '{search_query}' into search bar...")
    search_box.send_keys(search_query)
    time.sleep(1)
    
    # 4. Using click() method (Clicking the Google Search button)
    print("[*] Clicking the Google Search button...")
    search_button = driver.find_element(By.NAME, "btnK")
    search_button.click()
    time.sleep(3) # Wait for search results to load
    
    # 5. Using find_elements() and By.XPATH to extract multiple results
    print("\n[*] Extracting search results using By.XPATH...")
    results = driver.find_elements(By.XPATH, "//h3")
    
    print(f"    -> Found {len(results)} potential results.")
    print("-" * 40)
    for i, result in enumerate(results[:5], start=1): # Print top 5
        if result.text.strip():
            print(f"    {i}. {result.text}")
    print("-" * 40)

def automate_amazon(driver):
    """Navigate to Amazon, search for a product, extract data, and refresh."""
    print("\n[*] Navigating to Amazon...")
    driver.get("https://www.amazon.com")
    time.sleep(3) # Amazon takes a bit longer to load fully
    
    # 1. Using By.XPATH to locate the Amazon search bar
    print("[*] Locating Amazon search bar using By.XPATH...")
    search_box = driver.find_element(By.XPATH, "//input[@id='twotabsearchtextbox']")
    
    # 2. Using send_keys() 
    product = "Mechanical Keyboards"
    print(f"[*] Searching for '{product}'...")
    search_box.send_keys(product)
    time.sleep(1)
    
    # 3. Using click() method (Clicking the search icon)
    search_button = driver.find_element(By.XPATH, "//input[@type='submit']")
    search_button.click()
    time.sleep(3)
    
    # 4. Using find_elements() and By.CLASS_NAME to extract product titles
    # Note: Amazon uses compound classes, so we use a stable partial class name
    print("\n[*] Extracting product titles using By.CLASS_NAME...")
    products = driver.find_elements(By.CLASS_NAME, "a-text-normal")
    
    print(f"    -> Found {len(products)} product titles on the page.")
    print("-" * 40)
    for i, product in enumerate(products[:5], start=1): # Print top 5
        if product.text.strip():
            print(f"    {i}. {product.text}")
    print("-" * 40)
    
    # 5. Using driver.refresh()
    print("\n[*] Refreshing the page using driver.refresh()...")
    driver.refresh()
    time.sleep(3) # Wait for refresh to complete
    print("    -> Page refreshed successfully.")

def main():
    driver = None
    try:
        # Setup
        driver = setup_driver()
        
        # Execute Automations
        automate_google(driver)
        automate_amazon(driver)
        
        print("\n[+] Automation completed successfully!")
        
        # Pause to let user see the final state before closing
        time.sleep(3)
        
    except Exception as e:
        # Catching errors gracefully so the browser doesn't stay open in the background
        print(f"\n[!] An error occurred during automation: {e}")
        
    finally:
        # 6. Using driver.quit() to safely close the browser and end the WebDriver session
        if driver:
            print("\n[*] Closing the browser using driver.quit()...")
            driver.quit()

if __name__ == "__main__":
    main()
