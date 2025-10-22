# pipeline_fase1/data_load.py
import pandas as pd
import os

def cargar_datos(data_dir):
    """
    Carga los 3 archivos CSV crudos en DataFrames de Pandas.
    
    Args:
        data_dir (str): La ruta al directorio 'data'.

    Returns:
        tuple: (movies_df, ratings_df, tags_df) o (None, None, None) si falla.
    """
    try:
        MOVIE_FILE = os.path.join(data_dir, 'movie.csv')
        RATING_FILE = os.path.join(data_dir, 'rating.csv')
        TAG_FILE = os.path.join(data_dir, 'tag.csv')
        
        movies_df = pd.read_csv(MOVIE_FILE)
        ratings_df = pd.read_csv(RATING_FILE)
        tags_df = pd.read_csv(TAG_FILE)
        
        print("Archivos CSV cargados exitosamente.")
        return movies_df, ratings_df, tags_df
    
    except FileNotFoundError as e:
        print(f"Error: No se encontró el archivo en {e.filename}.")
        return None, None, None