import pandas as pd
import re
import logging

logger = logging.getLogger(__name__)

def clean_products(products):
    df = pd.DataFrame(products)
    logger.info(f"Initial records: {len(df)}")

    df = df.drop_duplicates(subset=['title', 'url'], keep='first')
    logger.info(f"After removing duplicates: {len(df)}")
    
    df['price'] = df['price'].apply(clean_price)

    df['title'] = df['title'].fillna("Unknown Product")
    df['description'] = df['description'].fillna("No description available")
    df['categories'] = df['categories'].fillna("Uncategorized")
    df['price'] = df['price'].fillna(0.0)
    df['rating'] = df['rating'].fillna(0)

    df['title'] = df['title'].str.strip()
    df['description'] = df['description'].str.strip()
    df['categories'] = df['categories'].str.strip()
 
    df['in_stock'] = df['in_stock'].astype(int)

    df['rating'] = df['rating'].astype(int)

    df = df.dropna(subset=['title', 'url'])
    
    logger.info(f"Final cleaned records: {len(df)}")
    
    return df

def clean_price(price_str):
    price_str = str(price_str).replace('€', '').replace(',', '.').strip()
    match = re.search(r'\d+[.,]?\d*', price_str)
    if match:
        return float(match.group())
    return 0.0
