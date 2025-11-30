#!/bin/bash

export AIRFLOW_HOME="$(pwd)/airflow"

export AIRFLOW__CORE__DAGS_FOLDER="$(pwd)/dags"

airflow db init

airflow users create \
    --username admin \
    --firstname Admin \
    --lastname User \
    --role Admin \
    --email admin@example.com \
    --password admin


airflow webserver --port 8080