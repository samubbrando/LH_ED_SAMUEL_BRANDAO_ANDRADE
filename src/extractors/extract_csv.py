import pandas as pd 
import os
from datetime import datetime

from util.save_on_csv import save_on_csv

def extract_csv_data(df: pd.DataFrame):
    # Definir o nome do diretório
    today = datetime.now().strftime("%Y-%m-%d")
    output_dir = f'../{today}/'
    os.makedirs(output_dir, exist_ok=True)

    try:
    
        # O arquivo em si
        save_on_csv("transacoes-gerais", df, output_dir)
        
        # Separação pelo tipo de transação
        tipos_transacao = df["nome_transacao"].unique()

        for tipo in tipos_transacao:
            transacoes = df.query(f"nome_transacao == '{tipo}'")
            transacoes = transacoes.drop("nome_transacao", axis=1)

            save_on_csv(f"transacoes_{tipo}", transacoes, output_dir)
        
        # Finalizado a extração
        return {
            "response": "Extração concluída com sucesso!",
            "success": True
        }

    except Exception as e:
        return {
            "response": f"Erro durante a extração ao CSV: {e}",
            "success": False
        }

if __name__ == "__main__":
    print(extract_csv_data(pd.read_csv("../transacoes.csv")))
