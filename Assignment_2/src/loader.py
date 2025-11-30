import sqlite3
import pandas as pd
import os
import logging

logger = logging.getLogger(__name__)

def load_to_database(df: pd.DataFrame, db_path="../data/output.db"):
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    conn = sqlite3.connect(db_path)

    create_table_query = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        price REAL,
        categories TEXT,
        rating INTEGER,
        description TEXT,
        in_stock INTEGER,
        url TEXT UNIQUE,
        scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    conn.execute(create_table_query)

    conn.execute("DELETE FROM products")
    logger.info("Cleared existing data from products table")

    df.to_sql('products', conn, if_exists='append', index=False)

    count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    logger.info(f"Successfully loaded {count} records to database")
    logger.info(f"Sample record: {conn.execute('SELECT * FROM products LIMIT 1').fetchone()}")
    conn.commit()

    conn.close()
    
    return True
