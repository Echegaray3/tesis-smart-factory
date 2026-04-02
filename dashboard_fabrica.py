import streamlit as st
import pulp
import time

st.set_page_config(page_title="Smart Machine Orquestador", layout="wide", page_icon="🏭")

# Configuración Visual
st.markdown("<h1 style='text-align: center; color: #2C3E50;'>🏭 Plataforma de Optimización Multidominio (Nivel 3)</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #7F8C8D;'>Demostración: Flota de Agentes Inteligentes y Herramientas Analíticas</h4>", unsafe_allow_html=True)
st.divider()

# Sidebar: Elección de Agente
st.sidebar.title("🤖 Flota Operacional")
st.sidebar.markdown("¿A qué Agente Especializado deseas consultar hoy?")
agente_seleccionado = st.sidebar.radio(
    "",
    ["⚙️ Agente de Producción (MILP)", "🔧 Agente de Mantenimiento", "📦 Agente de Inventarios"]
)

# --- PANEL DE PRODUCCIÓN ---
if agente_seleccionado == "⚙️ Agente de Producción (MILP)":
    st.header("⚙️ Agente Especializado en Producción")
    st.markdown("Este agente orquesta el motor matemático exacto (Branch & Cut) para maximizar la utilidad productiva, conectando tu lenguaje natural con el entorno `PuLP`.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📊 Datos de Planta en Tiempo Real (IoT/ERP)")
        madera_disp = st.slider("Stock de Madera detectado (kg)", 50, 300, 100, step=10)
        horas_disp = st.slider("Horas de Ensamblado disponibles", 50, 200, 90, step=10)
        
        st.markdown("**Costos y Rentabilidad**")
        ganancia_silla = st.number_input("Ganancia por Silla ($)", value=20)
        ganancia_mesa = st.number_input("Ganancia por Mesa ($)", value=30)
        
    with col2:
        st.subheader("🗣️ Input del Gerente")
        prompt = st.text_area("Prompt a la herramienta:", f"Calcula el plan óptimo de producción sabiendo que la bodega nos reportó {madera_disp} kg de madera y los operarios tienen {horas_disp} horas restantes de turno.")
        
        if st.button("🚀 Iniciar Orquestación (LLM + Solver)"):
            # Simular extracción JSON del LLM
            with st.spinner("🤖 El LLM (Cerebro Cognitivo) está procesando el lenguaje y formulando un Modelo JSON..."):
                time.sleep(2)
            
            # Ejecutar Matemática Exacta a través de la herramienta
            with st.spinner("⚙️ La Herramienta Solver (Motor Analítico) está ejecutando los cálculos puros sin IA..."):
                time.sleep(1)
                
                # Integración PuLP en el backend de la Web
                prob = pulp.LpProblem("MaxBeneficio", pulp.LpMaximize)
                sillas = pulp.LpVariable("Sillas", lowBound=0, cat='Integer')
                mesas = pulp.LpVariable("Mesas", lowBound=0, cat='Integer')
                
                prob += ganancia_silla * sillas + ganancia_mesa * mesas, "Ganancia Total"
                prob += 1 * sillas + 2 * mesas <= madera_disp, "Restriccion Madera"
                prob += 3 * sillas + 1 * mesas <= horas_disp, "Restriccion Horas"
                
                prob.solve(pulp.PULP_CBC_CMD(msg=False))
                
                estado = pulp.LpStatus[prob.status]
                obj = pulp.value(prob.objective)
                
            if estado == 'Optimal':
                st.success("✅ **Capa Analítica completada:** Óptimo Global matemático encontrado.")
                st.info(f"**📢 Respuesta Autónoma del Agente a Gerencia:**\n\nEstimado usuario, según las variables de piso que me describe, "
                        f"la estrategia operacional exacta es producir **{int(sillas.varValue)} Sillas** y **{int(mesas.varValue)} Mesas**. "
                        f"Esto generará exactamente **${int(obj)} USD** logrando respetar rigurosamente sus restricciones físicas de {horas_disp}h y {madera_disp}kg de material.")
                st.balloons()
            else:
                st.error("❌ El Motor Solver indica Inviabilidad Matemática con estos recursos. No se puede generar producción.")

# --- PANEL DE MANTENIMIENTO ---
elif agente_seleccionado == "🔧 Agente de Mantenimiento":
    st.header("🔧 Agente Predictivo de Mantenimiento")
    st.markdown("Este agente tiene acceso a herramientas de pronóstico estocástico (ej. Cadenas de Markov y Regresiones) para avisar sobre paradas críticas antes de que ocurran.")
    st.info("🚧 *Arquitectura Teórica: Módulo no conectado aún al sensor real por falta de hardware.*")
    
    st.subheader("Sensores Activos: Máquina Crítica 'Línea A - Extrusora V2'")
    temp = st.slider("Temperatura actual del rotor (°C)", 60, 150, 95)
    vibracion = st.slider("Nivel de Vibración (Hz)", 10, 100, 45)
    
    if st.button("🔍 Evaluar Riesgo y Tomar Decisión"):
        with st.spinner("🤖 Consultando historial CMMS y ejecutando Heurística predictiva..."):
            time.sleep(2)
            if temp > 110 or vibracion > 80:
                st.error("📢 **LLM Mantenimiento Estratégico:**\n\n⚠️ ¡Alerta Crítica! Las herramientas predictivas proyectan una rotura del rotor en menos de 4 horas operativas. Ordeno **detener la inyección al finalizar el lote actual** y agendar reemplazo de valeros para evitar lucro cesante prolongado.")
            else:
                st.success("📢 **LLM Mantenimiento Estratégico:**\n\nTodos los parámetros termodinámicos están nominales dentro del umbral probabilístico de confianza (98%). El modelo sugiere continuar producción sostenida y posponer mantenimiento menor hasta el próximo viernes.")

# --- PANEL DE INVENTARIO ---
elif agente_seleccionado == "📦 Agente de Inventarios":
    st.header("📦 Agente Estratégico de Cadena de Suministro")
    st.markdown("Agente encargado de conectar con algoritmos de previsión de Series Temporales (Machine Learning: ARIMA, LSTM) para dictaminar compras en ERP.")
    st.info("🚧 *Arquitectura Teórica: Faltan datos CSV de históricos para afinar modelo predictivo.*")
    
    mes = st.selectbox("Seleccione el periodo objetivo para la estrategia:", ["Julio 2026", "Agosto 2026", "Septiembre 2026"])
    if st.button("🔮 Generar Escenario Analítico"):
        with st.spinner("🤖 Compilando datos de Macroeconomía y ejecutando Regresores LSTM temporales..."):
            time.sleep(2)
        st.success(f"📢 **LLM Supply Chain Planner:**\n\nCon base en el motor estadístico, anticipamos un pico de demanda anormal de 4,500 unidades para **{mes}**. Analizando los tiempos de tránsito internacionales, le notifico que acabo de redactar automáticamente un borrador de Orden de Compra de materias primas a sus 2 proveedores asiáticos clave basada en la Fórmula de Wilson (EOQ). ¿Desea que la apruebe?")
