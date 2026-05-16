import os
import pandas as pd

URL_CATEGORIA = 'https://6a064bd3c83ba8ad9b3d618f.mockapi.io/api/user/categoria'
URL_ATTACK_ON_TITAN_CHARACTERS = 'https://api.attackontitanapi.com/characters'


def _obtener_json(url: str) -> dict:
    try:
        import requests
    except ImportError as exc:
        raise ImportError(
            'El paquete requests no está instalado. Instala con: pip install requests'
        ) from exc

    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def cargar_datos(url: str = URL_CATEGORIA) -> pd.DataFrame:
    """Descarga datos desde la API genérica y devuelve un DataFrame preparado."""
    datos = _obtener_json(url)
    df = pd.DataFrame(datos)
    if 'valor' in df.columns:
        df['valor'] = pd.to_numeric(df['valor'], errors='coerce')
    return df


def cargar_characters_attack_on_titan(url: str = URL_ATTACK_ON_TITAN_CHARACTERS) -> pd.DataFrame:
    """Descarga todos los personajes de la API Attack on Titan y devuelve un DataFrame."""
    resultados = []
    next_url = url

    while next_url:
        data = _obtener_json(next_url)
        resultados.extend(data.get('results', []))
        next_url = data.get('info', {}).get('next_page')

    df = pd.DataFrame(resultados)
    if 'gender' in df.columns:
        df['gender'] = df['gender'].fillna('Unknown').astype(str)
    if 'status' in df.columns:
        df['status'] = df['status'].fillna('Unknown').astype(str)
    return df


def guardar_dataframe_csv(df: pd.DataFrame, ruta_archivo: str):
    carpeta = os.path.dirname(ruta_archivo)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)
    df.to_csv(ruta_archivo, index=False)


if __name__ == '__main__':
    df = cargar_characters_attack_on_titan()
    print('Datos de Attack on Titan cargados:')
    print(df[['id', 'name', 'gender', 'status']].head())
    print('\nInformación del DataFrame:')
    print(df.info())
    ruta_reporte = os.path.join('data', 'reports', 'reporte_attack_on_titan_personajes.csv')
    guardar_dataframe_csv(df, ruta_reporte)
    print(f'Archivo CSV guardado en: {ruta_reporte}')

