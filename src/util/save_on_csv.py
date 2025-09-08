from pandas import DataFrame

def save_on_csv(file_name: str, content: DataFrame, path: str = ".") -> bool:
    """
    Salva o conteúdo no arquivo indicado em formato csv usando pandas.
    
    Args:
        file_name (str): Nome do arquivo onde vai ser salvo, sem extensão .csv
        content (DataFrame): Conteúdo no formato DataFrame a ser salvo no arquivo
        path (str): Path para o local onde deve ser salvo
    """
    
    try:
        # Salvar como CSV
        output_file = f'{path}/{file_name}.csv'
        content.to_csv(output_file, index=False)

        return True
    
    except Exception as e:
        print(f"An exception ocurred as it tried to save the csv: {e}")
        return False