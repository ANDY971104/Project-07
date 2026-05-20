import pandas as pd
import plotly.express as px
import streamlit as st

# --- Configuración de la página ---
st.set_page_config(page_title='Venta de Vehículos en EE.UU.', layout='wide')

# --- Cargar datos ---
car_data = pd.read_csv('vehicles_us.csv')

# --- Encabezado ---
st.header('🚗 Panel de Análisis — Anuncios de Venta de Vehículos en EE.UU.')
st.write(
    'Explora el conjunto de datos de anuncios de vehículos usados. '
    'Usa los controles a continuación para generar visualizaciones interactivas.'
)

# --- Métricas rápidas ---
col1, col2, col3 = st.columns(3)
col1.metric('Total de anuncios', f'{len(car_data):,}')
col2.metric('Precio promedio', f'${car_data["price"].mean():,.0f}')
col3.metric('Odómetro promedio', f'{car_data["odometer"].mean():,.0f} mi')

st.divider()

# --- Sección Histograma ---
st.subheader('📊 Distribución de precios')
build_histogram = st.checkbox('Mostrar histograma de precios')

if build_histogram:
    st.write('Histograma de la distribución de precios de los vehículos anunciados.')
    fig_hist = px.histogram(
        car_data,
        x='price',
        nbins=50,
        title='Distribución de Precios de Vehículos',
        labels={'price': 'Precio (USD)', 'count': 'Cantidad'},
        color_discrete_sequence=['#636EFA']
    )
    fig_hist.update_layout(bargap=0.1)
    st.plotly_chart(fig_hist, use_container_width=True)

st.divider()

# --- Sección Gráfico de Dispersión ---
st.subheader('🔵 Relación entre Odómetro y Precio')
build_scatter = st.checkbox('Mostrar gráfico de dispersión')

if build_scatter:
    st.write('Gráfico de dispersión: relación entre el odómetro y el precio, agrupado por condición del vehículo.')
    fig_scatter = px.scatter(
        car_data.dropna(subset=['odometer', 'price', 'condition']),
        x='odometer',
        y='price',
        color='condition',
        title='Odómetro vs. Precio por Condición del Vehículo',
        labels={
            'odometer': 'Odómetro (millas)',
            'price': 'Precio (USD)',
            'condition': 'Condición'
        },
        opacity=0.5
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

st.divider()

# --- Footer ---
st.caption('Datos: anuncios de venta de vehículos usados en EE.UU. | Proyecto TripleTen Sprint 7')
