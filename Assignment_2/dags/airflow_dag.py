from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os
import pandas as pd
import logging

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.scraper import scrape_products
from src.cleaner import clean_products
from src.loader import load_to_database

logger = logging.getLogger(__name__)

def scrape_task():
    logger.info("Starting scraping task...")

    products = scrape_products(max_pages=8)

    logger.info(f"Scraped {len(products)} products")

    return products

def clean_task(**context):
    logger.info("Starting cleaning task...")

    products = context['ti'].xcom_pull(task_ids='scrape')

    df = clean_products(products)

    logger.info(f"Cleaned data: {len(df)} records")

    return df.to_dict('records')

def load_task(**context):
    logger.info("Starting loading task...")

    data = context['ti'].xcom_pull(task_ids='clean')
    df = pd.DataFrame(data)

    db_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'output.db')
    
    load_to_database(df, db_path=db_path)

    logger.info(f"Successfully loaded {len(df)} records to database")


with DAG(
    dag_id='product_scraping_pipeline',
    start_date=datetime(2025, 11, 29),
    schedule='0 2 * * *',
    default_args={
        'retries': 2,
        'retry_delay': timedelta(minutes=5),
    },
) as dag:
    scrape = PythonOperator(
        task_id='scrape',
        python_callable=scrape_task,
    )

    clean = PythonOperator(
        task_id='clean',
        python_callable=clean_task,
        provide_context=True,
    )

    load = PythonOperator(
        task_id='load',
        python_callable=load_task,
        provide_context=True,
    )

    scrape >> clean >> load