# run_pipeline_fase1.py
import os
# --- CAMBIOS AQUÍ ---
from pipeline.data_load import cargar_datos
from pipeline.data_process import procesar_tags, procesar_ratings
from pipeline.data_transform import transformar_datos

# --- Definición de Rutas Principales ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
OUTPUT_DIR = os.path.join(BASE_DIR, 'data_limpia')

# Asegurarse de que el directorio de salida exista
os.makedirs(OUTPUT_DIR, exist_ok=True)
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'movies_procesados.csv')


def main():
    """
    Función orquestadora principal del pipeline.
    Ejecuta los pasos de carga, procesamiento y transformación.
    """
    print("--- Iniciando Pipeline de Datos V1.0 (Modular) ---")
    
    # 1. Cargar datos
    movies_df, ratings_df, tags_df = cargar_datos(DATA_DIR)
    if movies_df is None:
        print("Pipeline detenido. Faltan archivos en /data/.")
        return

    # 2. Procesar y agregar datos
    tags_agrupados_df = procesar_tags(tags_df)
    ratings_agrupados_df = procesar_ratings(ratings_df)

    # 3. Transformar y crear features
    df_final = transformar_datos(movies_df, tags_agrupados_df, ratings_agrupados_df)

    # 4. Guardar el archivo de salida
    try:
        df_final.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
        print(f"--- Pipeline completado. ---")
        print(f"Archivo limpio guardado en: {OUTPUT_FILE}")
        print("\nResumen del archivo final:")
        print(df_final.info())
    
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")

if __name__ == "__main__":
    main()