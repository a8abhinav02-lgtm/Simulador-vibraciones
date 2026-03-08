import streamlit as st
import numpy as np
import plotly.graph_objects as go

# Configuración de la página
st.set_page_config(page_title="Simulador de Intuición Vibratoria v1.0", layout="wide")

st.title("🛠️ Simulador de Fenómenos Vibratorios - Nivel 2")
st.markdown("---")

# --- SIDEBAR: CONTROLES DE ENTRENAMIENTO ---
st.sidebar.header("Configuración de la Máquina")
rpm = st.sidebar.number_input("Velocidad de Giro (RPM)", min_value=100, max_value=10000, value=1800)
f_hz = rpm / 60

st.sidebar.subheader("Ajuste de Fallas (mm/s)")
amp_1x = st.sidebar.slider("1x - Desbalance", 0.0, 25.0, 5.0)
amp_2x = st.sidebar.slider("2x - Desalineación", 0.0, 15.0, 0.0)
fase_2x = st.sidebar.slider("Fase de 2x (Grados)", 0, 360, 180)
amp_3x = st.sidebar.slider("3x - Soltura / Holgura", 0.0, 10.0, 0.0)

# --- LÓGICA DE GENERACIÓN DE SEÑAL ---
# Generamos 10 ciclos para que el novato vea la repetición
duracion = (1/f_hz) * 10 
t = np.linspace(0, duracion, 2000)
w = 2 * np.pi * f_hz

# Ecuación: V(t) = A1*sin(wt) + A2*sin(2wt + phi) + A3*sin(3wt)
y1 = amp_1x * np.sin(w * t)
y2 = amp_2x * np.sin(2 * w * t + np.radians(fase_2x))
y3 = amp_3x * np.sin(3 * w * t)
señal_total = y1 + y2 + y3

# --- VISUALIZACIÓN ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("TWF: Forma de Onda en el Tiempo")
    fig_twf = go.Figure()
    fig_twf.add_trace(go.Scatter(x=t, y=señal_total, line=dict(color='#00fbff', width=2)))
    fig_twf.update_layout(xaxis_title="Tiempo (s)", yaxis_title="Velocidad (mm/s)", template="plotly_dark")
    st.plotly_chart(fig_twf, use_container_width=True)

with col2:
    st.subheader("Espectro de Frecuencia")
    # FFT Simplificada para entrenamiento
    frecuencias = [1, 2, 3]
    amplitudes = [amp_1x, amp_2x, amp_3x]
    
    fig_fft = go.Figure()
    fig_fft.add_bar(x=[f"{f}x" for f in frecuencias], y=amplitudes, marker_color='#ff4b4b')
    fig_fft.update_layout(xaxis_title="Orden", yaxis_title="Amplitud (mm/s)", template="plotly_dark")
    st.plotly_chart(fig_fft, use_container_width=True)

# --- SECCIÓN PEDAGÓGICA ---
st.markdown("### 📚 Guía de Diagnóstico Rápido")
expander = st.expander("Haz clic para ver la lógica de la falla actual")
if amp_2x > amp_1x * 0.5:
    expander.write("**Diagnóstico probable:** Desalineación detectada por alta presencia de 2x.")
elif amp_3x > 1.0:
    expander.write("**Diagnóstico probable:** Soltura mecánica o holgura debido a múltiples armónicos.")
else:
    expander.write("**Estado:** Predomina el componente de 1x (posible desbalance residual).")