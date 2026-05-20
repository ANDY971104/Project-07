# Panel de Análisis — Venta de Vehículos en EE.UU.

## Descripción

Aplicación web interactiva desarrollada con **Streamlit** para el análisis exploratorio de anuncios de venta de vehículos usados en Estados Unidos.

La aplicación permite visualizar de forma rápida e intuitiva patrones en los datos, como la distribución de precios y la relación entre el odómetro y el precio según la condición del vehículo.

## Funcionalidades

- **Histograma de precios**: visualiza cómo se distribuyen los precios de los vehículos anunciados.
- **Gráfico de dispersión**: explora la relación entre el odómetro y el precio, agrupado por condición del vehículo.
- **Métricas rápidas**: total de anuncios, precio promedio y odómetro promedio al cargar la app.

## Tecnologías utilizadas

- [Python 3](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [Pandas](https://pandas.pydata.org/)

## Cómo ejecutar localmente

1. Clona el repositorio:
   ```bash
   git clone https://github.com/tu_usuario/tu_repositorio.git
   cd tu_repositorio
   ```

2. Crea y activa el entorno virtual:
   ```bash
   python -m venv vehicles_env
   vehicles_env\Scripts\activate  # Windows
   source vehicles_env/bin/activate  # Mac/Linux
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

4. Ejecuta la aplicación:
   ```bash
   streamlit run app.py
   ```

## Dataset

El archivo `vehicles_us.csv` contiene más de 51,000 anuncios de vehículos usados con columnas como precio, año del modelo, condición, odómetro, tipo de combustible, transmisión y más.

## Demo

La aplicación está desplegada en Render:  
**[https://project-07-ft96.onrender.com](https://project-07-ft96.onrender.com)**