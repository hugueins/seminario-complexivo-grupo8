# preview_data_limpia.py
import pandas as pd
import os

# --- Definición de Rutas ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_LIMPIA_DIR = os.path.join(BASE_DIR, 'data_limpia')
PROCESSED_FILE = os.path.join(DATA_LIMPIA_DIR, 'movies_procesados.csv')

def preview_data():
    """
    Carga el archivo procesado y muestra un resumen.
    """
    print(f"--- Vista Preliminar de {PROCESSED_FILE} ---")
    try:
        # 1. Cargar los datos limpios
        df = pd.read_csv(PROCESSED_FILE)
        
        # 2. Mostrar un resumen (info)
        print("\n[ Resumen (info) ]")
        # Usamos memory_usage='deep' para una mejor idea del tamaño
        df.info(memory_usage='deep')
        
        # 3. Mostrar las primeras 5 filas (head)
        print("\n\n[ Vista Preliminar (head) ]")
        print(df.head())

    except FileNotFoundError:
        print(f"\n¡ERROR!")
        print(f"No se encontró el archivo en {PROCESSED_FILE}")
        print("Asegúrate de haber ejecutado 'python pipeline_fase1.py' primero.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    preview_data()