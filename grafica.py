import os
import matplotlib.pyplot as plt
from carga import cargar_characters_attack_on_titan


def generar_grafico(df, ruta_salida, tipo='bar', x='categoria', y='valor', titulo=None,
                    xlabel=None, ylabel=None, color='blue', figsize=(10, 6), dpi=300):
    """Genera un gráfico a partir de un DataFrame y guarda la imagen en disco."""
    if df is None or df.empty:
        raise ValueError('El DataFrame está vacío. Carga datos antes de generar la gráfica.')

    carpeta = os.path.dirname(ruta_salida)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)

    plt.figure(figsize=figsize)

    if tipo == 'bar':
        df.plot(kind='bar', x=x, y=y, color=color)
    elif tipo == 'pie':
        df.plot(kind='pie', y=y, labels=df[x], autopct='%1.1f%%', legend=False, colors=[color])
    else:
        df.plot(kind=tipo, x=x, y=y, color=color)

    plt.title(titulo or 'Gráfico de datos')
    plt.xlabel(xlabel or x)
    plt.ylabel(ylabel or y)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=dpi, bbox_inches='tight')
    plt.close()
    return ruta_salida


def generar_dataframe_conteo(df, columna):
    """Genera un DataFrame con el conteo de valores únicos de una columna."""
    if columna not in df.columns:
        raise ValueError(f'La columna {columna} no existe en el DataFrame.')
    conteo = df[columna].fillna('Unknown').astype(str).value_counts().reset_index()
    conteo.columns = [columna, 'count']
    return conteo


def guardar_reporte_imagenes(df, ruta_base='./data/reports/reporte', x='categoria', y='valor', titulo=None):
    """Guarda el gráfico en PNG, SVG y PDF usando el mismo DataFrame."""
    formatos = ['png', 'svg', 'pdf']
    rutas = []
    for fmt in formatos:
        ruta = f'{ruta_base}.{fmt}'
        generar_grafico(df, ruta, x=x, y=y, titulo=titulo, xlabel=x, ylabel=y)
        rutas.append(ruta)
    return rutas


if __name__ == '__main__':
    df = cargar_characters_attack_on_titan()
    df_gender = generar_dataframe_conteo(df, 'gender')

    print('Conteo por género:')
    print(df_gender)

    rutas = guardar_reporte_imagenes(
        df_gender,
        ruta_base='./data/reports/reporte_attack_on_titan_gender',
        x='gender',
        y='count',
        titulo='Personajes de Attack on Titan por género'
    )

    print('Imágenes creadas:')
    for ruta in rutas:
        print('-', ruta)
