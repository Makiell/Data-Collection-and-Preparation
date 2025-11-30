#!/bin/bash

export AIRFLOW_HOME="$(pwd)/airflow"

export AIRFLOW__CORE__DAGS_FOLDER="$(pwd)/dags"

airflow scheduler