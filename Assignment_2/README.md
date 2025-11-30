# E-commerce Product Scraping Pipeline

A complete data pipeline that scrapes product data from Oxylabs Sandbox (https://sandbox.oxylabs.io/products), cleans it, and stores it in SQLite database with Airflow

## Website Description

https://sandbox.oxylabs.io/products

This is a dynamic e-commerce website that displays video game products. The site features:
- Dynamic pagination (94 pages, ~3000 products total)
- Product cards with title, price, categories, ratings, descriptions, and stock status

## Project Structure

```
project/
│ README.md
│ requirements.txt
│ start_scheduler.sh
│ start_webserver.sh
│ 
├── dags/
│   └── airflow_dag.py
├── src/
│   ├── scraper.py
│   ├── cleaner.py
│   └── loader.py
└── data/
    └── output.db
```

## Installation

### 1. Install Python Dependencies

```bash
python -m venv venv

pip install -r requirements.txt
```

## Running the Pipeline

#### Step 1. webserver

```bash
./start_webserver
```

#### Step 2. scheduler

```bash
./start_scheduler
```

#### Step 3: Access UI

1. Open browser: http://localhost:8080
2. Login with username: `admin`, password: `admin`
3. Find DAG: `product_scraping_pipeline`
4. Click button to trigger manually

## Pipeline Details

### 1. Scraping (scraper.py)

- Scrapes 8 pages (256 products) by default
- Extracts: title, price, categories, rating, description, stock status, URL
- Handles dynamic content loading with explicit waits

### 2. Cleaning (cleaner.py)

- Removes duplicate products (by title + URL)
- Cleans price data (removes currency symbols, converts to float)
- Handles missing values with defaults
- Normalizes text fields (strips whitespace, removes extra spaces)
- Converts boolean stock status to integer (0/1)
- Ensures data types are correct

### 3. Loading (loader.py)

- Creates SQLite database at `data/output.db`
- Table schema:
  ```sql
  CREATE TABLE products (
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
  ```
- Clears old data and inserts fresh data on each run

### 4. Automation (airflow_dag.py)

- DAG runs once per day (`schedule='0 2 * * *'`)
- 2 retries with 5-minute delay
- Tasks execute in sequence: scrape → clean → load
- Uses XCom for data passing between tasks


## Expected Output

After successful execution:

1. **Database file**: `data/output.db` containing products table
2. **Record count**: 256 products (8 pages × 32 products/page)

### Verify Data

```bash
sqlite3 data/output.db "SELECT COUNT(*) FROM products;"
sqlite3 data/output.db "SELECT title, price, in_stock FROM products LIMIT 5;"
```