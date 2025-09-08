import psycopg2
import pandas as pd
import os
from datetime import datetime

from util.save_on_csv import save_on_csv

def extract_sql_data(verbose: bool = False) -> dict:
    # Configurações de conexão (as mesmas do docker-compose)
    db_config = {
        'host': 'localhost',
        'port': 55432,
        'database': 'banvic',
        'user': 'data_engineer',
        'password': 'v3rysecur&pas5w0rd'
    }
    
    # Criar diretório para os arquivos CSV
    today = datetime.now().strftime("%Y-%m-%d")
    output_dir = f'../{today}/'
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        # Conectar ao banco de dados
        db = psycopg2.connect(**db_config) 
        cursor = db.cursor()
        
        # Listar todas as tabelas do banco
        cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
        """)
        
        tables = cursor.fetchall()
        
        # Extrair dados de cada tabela
        for table in tables:
            table_name = table[0]
            if verbose: print(f"Extraindo dados da tabela: {table_name}")
            
            # Consultar todos os dados da tabela
            query = f"SELECT * FROM {table_name}"
            df = pd.read_sql_query(query, db)

            saved_on_csv = save_on_csv(table_name, df, output_dir) 
            
            if saved_on_csv and verbose:
                print(f"Dados salvos em: {table_name}.csv")
            elif verbose:
                print(f"Dados NÃO puderam ser salvos em {table_name}.csv")
        
        return {
            "response": "Extração concluída com sucesso!",
            "success": True
        }
    
    except Exception as e:
        return { 
            "response": f"Erro durante a extração ao SQL: {e}",
            "success": False
        }
    
    finally:
        # Fechar conexão
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            db.close()

if __name__ == "__main__":
    print(extract_sql_data(verbose = True))
