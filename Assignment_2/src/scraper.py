from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time
import logging

logger = logging.getLogger(__name__)

def scrape_products(max_pages=None):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    
    products = []
    current_page = 1
    
    try:
        url = "https://sandbox.oxylabs.io/products"
        driver.get(url)
        
        while True:
            logger.info(f"Scraping page {current_page}...")

            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "product-card"))
            )

            time.sleep(3)

            product_cards = driver.find_elements(By.CLASS_NAME, "product-card")
            
            for card in product_cards:
                title = card.find_element(By.CLASS_NAME, "title").text
                price = card.find_element(By.CLASS_NAME, "price-wrapper").text

                category_elements = card.find_elements(By.CSS_SELECTOR, ".category span")
                categories = [cat.text for cat in category_elements]

                stars = len(card.find_elements(By.CSS_SELECTOR, ".rating svg"))
                
                description = card.find_element(By.CLASS_NAME, "description").text

                try:
                    card.find_element(By.CLASS_NAME, "in-stock")
                    in_stock = True
                except Exception:
                    in_stock = False

                product_url = card.find_element(By.CLASS_NAME, "card-header").get_attribute("href")
                
                products.append({
                    "title": title,
                    "price": price,
                    "categories": ", ".join(categories),
                    "rating": stars,
                    "description": description,
                    "in_stock": in_stock,
                    "url": product_url
                })
            
            logger.info(f"Scraped {len(product_cards)} products from page {current_page}")

            if current_page >= max_pages:
                break

            next_page_link = driver.find_element(By.CSS_SELECTOR, "a[rel='next']")
            next_page_link.click()
            
            current_page += 1
    
    finally:
        driver.quit()
    
    logger.info(f"Total products scraped: {len(products)}")
    return products
