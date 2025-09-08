from airflow.decorators import dag, task
from datetime import datetime

import pandas as pd

import logging

from extractors.extract_sql import extract_sql_data
from extractors.extract_csv import extract_csv_data

LOGGER = logging.getLogger(__name__)

extract_sql_data()
@dag(
    dag_id="banvic_etl_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule="35 4 * * *",
    catchup=False,
    tags=["banvic"],
    default_args={
            'owner': 'banvic',
        }
) 
def banvic_dag():
    """
    Vai executar a chamada de forma simultânea de ambas as funções.
    """
    
    @task
    def sql_extraction():
        return extract_sql_data()


    @task
    def csv_extraction():
        csv_path = "../transacoes.csv"
        df = pd.read_csv(csv_path)
        
        return extract_csv_data(df)
    
    @task
    def verify_completion(sql_result, csv_result):
        """Verify both extractions completed"""
        LOGGER.info("Both extractions completed successfully!")
        LOGGER.info(f"SQL result: {sql_result}")
        LOGGER.info(f"CSV result: {csv_result}")
        return {"sql": sql_result, "csv": csv_result}

    sql_task = sql_extraction()
    csv_task = csv_extraction()
    verify_task = verify_completion(sql_task, csv_task)

    [sql_task, csv_task] >> verify_task 

banvic_dag()
