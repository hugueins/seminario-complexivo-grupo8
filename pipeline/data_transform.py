# pipeline_fase1/data_transform.py
import pandas as pd

def transformar_datos(movies_df, tags_agrupados_df, ratings_agrupados_df):
    """
    Fusiona los DataFrames procesados y crea la columna 'perfil_de_contenido'.
    
    Args:
        movies_df (pd.DataFrame): El DataFrame de películas.
        tags_agrupados_df (pd.DataFrame): El DataFrame de tags procesados.
        ratings_agrupados_df (pd.DataFrame): El DataFrame de ratings procesados.

    Returns:
        pd.DataFrame: El DataFrame final y limpio.
    """
    print("Fusionando DataFrames...")
    
    # 1. Lógica de Fusión (Merge)
    # Empezar con la tabla principal de películas
    df_final = movies_df
    
    # Añadir la información de tags (Left Join)
    df_final = pd.merge(df_final, tags_agrupados_df, on='movieId', how='left')
    
    # Añadir la información de ratings (Left Join)
    df_final = pd.merge(df_final, ratings_agrupados_df, on='movieId', how='left')

    print("Limpiando datos post-fusión y creando features...")

    # 2. Lógica de Limpieza (Post-Fusión)
    # Rellenar nulos creados por el 'how=left'
    df_final['tags_agrupados'] = df_final['tags_agrupados'].fillna('')
    df_final['rating_promedio'] = df_final['rating_promedio'].fillna(0)
    df_final['total_ratings'] = df_final['total_ratings'].fillna(0).astype(int)

    # 3. Lógica de Transformación (Feature Engineering)
    # Limpiar géneros
    df_final['genres'] = df_final['genres'].str.replace('|', ' ', regex=False)
    
    # Crear el perfil de contenido
    df_final['perfil_de_contenido'] = df_final['genres'] + ' ' + df_final['tags_agrupados']
    df_final['perfil_de_contenido'] = df_final['perfil_de_contenido'].str.replace(r'\s+', ' ', regex=True).str.strip()

    print("Transformación y feature engineering completados.")
    return df_final