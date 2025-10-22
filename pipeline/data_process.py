# pipeline_fase1/data_process.py
import pandas as pd

def procesar_tags(tags_df):
    """
    Agrupa los tags por película y maneja tipos de datos mixtos (limpieza).
    
    Args:
        tags_df (pd.DataFrame): El DataFrame crudo de tags.

    Returns:
        pd.DataFrame: Un DataFrame con [movieId, tags_agrupados]
    """
    print("Procesando y limpiando tags...")
    
    # Lógica de limpieza y agregación (groupby + apply + lambda)
    tags_agg = tags_df.groupby('movieId')['tag'].apply(
        lambda x: ' '.join(str(tag) for tag in x if pd.notna(tag))
    ).reset_index()
    
    tags_agg = tags_agg.rename(columns={'tag': 'tags_agrupados'})
    print("Tags agrupados y limpiados.")
    return tags_agg

def procesar_ratings(ratings_df):
    """
    Agrupa los ratings por película para calcular el promedio y el conteo.
    
    Args:
        ratings_df (pd.DataFrame): El DataFrame crudo de ratings.

    Returns:
        pd.DataFrame: Un DataFrame con [movieId, rating_promedio, total_ratings]
    """
    print("Procesando y agregando ratings...")
    
    # Lógica de agregación (groupby + agg)
    ratings_agg = ratings_df.groupby('movieId')['rating'].agg(
        rating_promedio='mean',
        total_ratings='count'
    ).reset_index()
    
    ratings_agg['rating_promedio'] = ratings_agg['rating_promedio'].round(2)
    print("Ratings agregados (promedio y total).")
    return ratings_agg