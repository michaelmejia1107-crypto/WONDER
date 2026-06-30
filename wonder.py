import streamlit as st
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

# 1. CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(
    page_title="WONDER", 
    page_icon="⚡", 
    layout="centered"
)

# 2. BARRA LATERAL: CONFIGURACIÓN GENERAL
st.sidebar.markdown("## Configuración")
modo_oscuro = st.sidebar.toggle("Modo Oscuro", value=False)
st.sidebar.markdown("---")

# 3. PRIMER NIVEL DE NAVEGACIÓN
st.sidebar.markdown("### Áreas de Estudio")
area_principal = st.sidebar.radio(
    "Selecciona un Área:",
    [
        "Electrostática y Circuitos", 
        "Cuerpos Cargados", 
        "Potencial y Energía Potencial",
        "Magnetismo",
        "Selector de Velocidades",
        "Complementos"
    ]
)

st.sidebar.markdown("---")

# 4. SEGUNDO NIVEL DE NAVEGACIÓN
opcion = None
if area_principal == "Electrostática y Circuitos":
    st.sidebar.markdown("### Módulos Disponibles")
    opcion = st.sidebar.selectbox(
        "Selecciona el simulador:",
        ["Fuerza Eléctrica (Coulomb)", "Campo Eléctrico", "Asociación de Resistencias", "Asociación de Capacitores", "Ley de Ohm"]
    )
elif area_principal == "Cuerpos Cargados":
    st.sidebar.markdown("### Módulos Disponibles")
    opcion = st.sidebar.selectbox(
        "Selecciona el enfoque:",
        ["Ley de Gauss", "Cálculo de Densidades de Carga"]
    )
    if opcion == "Ley de Gauss":
        geometria_gauss = st.sidebar.selectbox(
            "Selecciona la geometría:",
            [
                "Línea Cargada (Infinita)", "Superficie Infinita (Plano)", 
                "Cilindro Macizo Infinito", "Cilindro Macizo Finito",
                "Cilindro Hueco Infinito", "Cilindro Hueco Finito",
                "Esfera Sólida (Simétrica)", "Esfera Hueca / Cascarón"
            ]
        )
elif area_principal == "Magnetismo":
    st.sidebar.markdown("### Módulos Disponibles")
    opcion = st.sidebar.selectbox(
        "Selecciona el fenómeno:",
        ["Fuerza de Lorentz", "Fuerza de Lorentz Generalizada", "Ley de Biot-Savart", "Ley de Ampère"]
    )
    if opcion == "Ley de Ampère":
        geometria_ampere = st.sidebar.selectbox(
            "Geometría de Ampère:",
            ["Solenoide", "Toroide", "Cilindro Conductor"]
        )
elif area_principal == "Complementos":
    st.sidebar.markdown("### Submódulos")
    opcion = st.sidebar.selectbox(
        "Selecciona una sección:",
        ["Documentales", "Aplicaciones Recomendadas"]
    )

# 5. ESTILOS CSS PERSONALIZADOS
if modo_oscuro:
    bg_color = "#121212"
    text_color = "#E0E0E0"
    title_color = "#64B5F6"
    header_color = "#90CAF9"
    grid_style = "white"
else:
    bg_color = "#FFFFFF"
    text_color = "#212121"
    title_color = "#1E88E5"
    header_color = "#0D47A1"
    grid_style = "black"

st.markdown(f"""
    <style>
    .stApp {{
        background-color: {bg_color} !important;
        color: {text_color} !important;
        transition: background-color 0.4s ease, color 0.4s ease;
    }}
    .main-title {{ 
        font-size: 38px; font-weight: bold; color: {title_color}; text-align: center;
    }}
    .section-header {{ 
        font-size: 24px; font-weight: bold; color: {header_color}; margin-top: 20px;
    }}
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="main-title">⚡ WONDER PHYSICS SIMULATOR</p>', unsafe_allow_html=True)
st.subheader("Laboratorio Virtual Interactivo desarrollado por estudiantes de la Universidad de Cuenca")
st.markdown("---")

# Constantes globales
epsilon_0 = 8.854e-12
k_coulomb = 8.99e9
mu_0 = 4 * np.pi * 1e-7

# =============================================================
# LÓGICA DE RENDERIZADO POR ÁREAS
# =============================================================

if area_principal == "Electrostática y Circuitos":
    
    if opcion == "Fuerza Eléctrica (Coulomb)":
        st.markdown('<p class="section-header">Fuerza Eléctrica entre Cargas Puntuales</p>', unsafe_allow_html=True)
        st.latex(r"F = k \cdot \frac{|q_1 \cdot q_2|}{r^2}")
        
        col1, col2 = st.columns(2)
        with col1:
            q1 = st.number_input("Carga 1 (q1) en µC:", value=5.0, step=1.0)
            q2 = st.number_input("Carga 2 (q2) en µC:", value=-3.0, step=1.0)
        with col2:
            r = st.number_input("Distancia (r) en metros:", min_value=0.1, value=1.0, step=0.1)
        
        fuerza = k_coulomb * (abs(q1 * 1e-6 * q2 * 1e-6) / (r**2))
        st.success(f"Fuerza Eléctrica Magnitud: {fuerza:.4f} N")
        
        # --- REPRESENTACIÓN GRÁFICA DINÁMICA ---
        fig, ax = plt.subplots(figsize=(6, 2))
        fig.patch.set_facecolor(bg_color)
        ax.set_facecolor(bg_color)
        
        # Posiciones de las bolitas fijas para visualización
        x1, x2 = 1.0, 1.0 + r
        y1, y2 = 0.0, 0.0
        
        # Colores según el signo de la carga
        c1 = '#E53935' if q1 > 0 else '#1E88E5'
        c2 = '#E53935' if q2 > 0 else '#1E88E5'
        
        ax.scatter([x1, x2], [y1, y2], color=[c1, c2], s=[400, 400], zorder=3)
        ax.text(x1, 0.2, f"{q1} µC", color=text_color, ha='center', weight='bold')
        ax.text(x2, 0.2, f"{q2} µC", color=text_color, ha='center', weight='bold')
        
        # Dirección de las flechas (Atracción vs Repulsión)
        repulsion = (q1 * q2 > 0)
        direccion = 1 if repulsion else -1
        
        # Dibujar flechas de fuerza
        ax.arrow(x1, 0, -0.3 * r * direccion, 0, head_width=0.08, head_length=0.05*r, fc='#4CAF50', ec='#4CAF50', linewidth=2)
        ax.arrow(x2, 0, 0.3 * r * direccion, 0, head_width=0.08, head_length=0.05*r, fc='#4CAF50', ec='#4CAF50', linewidth=2)
        
        ax.set_xlim(x1 - 0.5*r, x2 + 0.5*r)
        ax.set_ylim(-0.5, 0.5)
        ax.axis('off')
        st.pyplot(fig)

    elif opcion == "Campo Eléctrico":
        st.markdown('<p class="section-header">Campo Eléctrico de una Carga Puntual</p>', unsafe_allow_html=True)
        st.latex(r"E = k \cdot \frac{|Q|}{r^2}")
        col1, col2 = st.columns(2)
        with col1:
            q_source = st.number_input("Carga fuente (Q) en µC:", value=2.0)
        with col2:
            r = st.number_input("Distancia del punto (r) en metros:", min_value=0.01, value=0.2)
        
        campo = k_coulomb * (abs(q_source * 1e-6) / (r**2))
        st.success(f"Intensidad del Campo Eléctrico (E): {campo:.4e} N/C")

    elif opcion == "Asociación de Resistencias":
        st.markdown('<p class="section-header">Asociación de Resistencias</p>', unsafe_allow_html=True)
        tipo_circuito = st.radio("Conexión:", ["Serie", "Paralelo"])
        num_elementos = st.slider("Resistencias:", 2, 5, 3)
        valores = [st.number_input(f"R{i+1} (Ω)", min_value=0.1, value=10.0, key=f"R_{i}") for i in range(num_elementos)]
        
        req = sum(valores) if tipo_circuito == "Serie" else 1 / sum(1 / r for r in valores)
        st.success(f"Resistencia Equivalente Total: {req:.2f} Ω")

        # --- DIBUJO DEL ESQUEMA DEL CIRCUITO ---
        fig, ax = plt.subplots(figsize=(6, 2))
        fig.patch.set_facecolor(bg_color); ax.set_facecolor(bg_color)
        G = nx.Graph()
        text_node_color = "black" if not modo_oscuro else "white"
        
        if tipo_circuito == "Serie":
            nodos = ["A"] + [f"R{i+1}\n({valores[i]}Ω)" for i in range(num_elementos)] + ["B"]
            for i in range(len(nodos)-1): G.add_edge(nodos[i], nodos[i+1])
            pos = {n: (idx, 0) for idx, n in enumerate(nodos)}
        else:
            pos = {"A": (0, 0), "B": (4, 0)}
            for i in range(num_elementos):
                nodo_r = f"R{i+1}\n({valores[i]}Ω)"
                G.add_edge("A", nodo_r); G.add_edge(nodo_r, "B")
                pos[nodo_r] = (2, 1 - (i * 2 / (num_elementos - 1)) if num_elementos > 1 else 0)
                
        nx.draw(G, pos, with_labels=True, node_color="#1E88E5", node_size=1000, font_size=8, font_color=text_node_color, ax=ax)
        st.pyplot(fig)

    elif opcion == "Asociación de Capacitores":
        st.markdown('<p class="section-header">Asociación de Capacitores</p>', unsafe_allow_html=True)
        tipo_circuito = st.radio("Conexión:", ["Serie", "Paralelo"])
        num_elementos = st.slider("Capacitores:", 2, 5, 3)
        valores = [st.number_input(f"C{i+1} (µF)", min_value=0.1, value=5.0, key=f"C_{i}") for i in range(num_elementos)]
        
        ceq = sum(valores) if tipo_circuito == "Paralelo" else 1 / sum(1 / c for c in valores)
        st.success(f"Capacitancia Equivalente Total: {ceq:.2f} µF")

    elif opcion == "Ley de Ohm":
        st.markdown('<p class="section-header">Ley de Ohm</p>', unsafe_allow_html=True)
        v = st.number_input("Voltaje (V):", value=12.0)
        r = st.number_input("Resistencia (R):", min_value=0.1, value=6.0)
        st.info(f"Corriente resultante (I): {v / r:.2f} A")

# --- ÁREA 2: CUERPOS CARGADOS ---
elif area_principal == "Cuerpos Cargados":
    
    if opcion == "Ley de Gauss":
        st.markdown('<p class="section-header">Estudio con Ley de Gauss</p>', unsafe_allow_html=True)
        st.write("""
        **¿Qué es una superficie gaussiana?** Es una envoltura cerrada imaginaria tridimensional elegida estratégicamente según la simetría del cuerpo.
        Su propósito es que el campo eléctrico sea constante o paralelo al diferencial de área, simplificando la integral de flujo.
        """)
        st.latex(r"\oint \vec{E} \cdot d\vec{A} = \frac{Q_{enc}}{\varepsilon_0}")

        # GRÁFICO GEOMÉTRICO ESQUEMÁTICO DE SOPORTE PARA GAUSS
        fig, ax = plt.subplots(figsize=(4, 2.5))
        fig.patch.set_facecolor(bg_color); ax.set_facecolor(bg_color)

        if "Cilindro" in geometria_gauss or "Línea" in geometria_gauss:
            st.code("       ┌───────────────┐\n  ====│   (======)    │====  <- Cuerpo Lineal/Cilíndrico\n       └───────────────┘\n       └── Superficie Gaussiana Cilíndrica ──┘", language="text")
        else:
            st.code("       / * * * * \\\n     * ┌───┐    * \n    * │ Q │     * <- Esfera Cargada Central\n     * └───┘    * \n       \\ * * * * /\n     └── Superficie Gaussiana Esférica ──┘", language="text")

        if geometria_gauss == "Línea Cargada (Infinita)":
            st.latex(r"E = \frac{\lambda}{2\pi \varepsilon_0 \cdot r}")
            lambda_c = st.number_input("Densidad lineal (λ) en µC/m:", value=1.0)
            r = st.number_input("Distancia radial (r) en m:", min_value=0.01, value=0.1)
            campo = (lambda_c * 1e-6) / (2 * np.pi * epsilon_0 * r)
            st.success(f"Campo Eléctrico (E): {campo:.4e} N/C")

        elif geometria_gauss == "Superficie Infinita (Plano)":
            st.latex(r"E = \frac{\sigma}{2\varepsilon_0}")
            sigma_c = st.number_input("Densidad superficial (σ) en µC/m²:", value=2.0)
            campo = (sigma_c * 1e-6) / (2 * epsilon_0)
            st.success(f"Campo Eléctrico (E): {campo:.4e} N/C")

        elif geometria_gauss == "Cilindro Macizo Infinito":
            rho = st.number_input("Densidad volumétrica (ρ) en µC/m³:", value=3.0)
            R = st.number_input("Radio del cilindro real (R) en m:", min_value=0.01, value=0.2)
            r = st.number_input("Punto de evaluación (r) en m:", min_value=0.01, value=0.25)
            rho_r = rho * 1e-6
            if r < R:
                st.latex(r"E = \frac{\rho \cdot r}{2\varepsilon_0}")
                campo = (rho_r * r) / (2 * epsilon_0)
            else:
                st.latex(r"E = \frac{\rho \cdot R^2}{2\varepsilon_0 \cdot r}")
                campo = (rho_r * (R**2)) / (2 * epsilon_0 * r)
            st.success(f"Campo Eléctrico (E): {campo:.4e} N/C")

        elif geometria_gauss == "Cilindro Macizo Finito":
            st.latex(r"E \approx \frac{Q}{2\pi \varepsilon_0 \cdot r \cdot L}")
            q = st.number_input("Carga neta uniforme (Q) en µC:", value=5.0)
            L = st.number_input("Longitud del cuerpo (L) en m:", value=2.0)
            r = st.number_input("Distancia radial (r) en m:", min_value=0.01, value=0.5)
            campo = (q * 1e-6) / (2 * np.pi * epsilon_0 * r * L)
            st.success(f"Campo Eléctrico Aproximado: {campo:.4e} N/C")

        elif geometria_gauss == "Cilindro Hueco Infinito":
            R_ext = st.number_input("Radio exterior (R) en m:", value=0.3)
            r = st.number_input("Punto de evaluación (r) en m:", value=0.4)
            sigma = st.number_input("Densidad superficial (σ) en µC/m²:", value=2.0)
            if r < R_ext:
                st.warning("E = 0 N/C (La región interna hueca no encierra ninguna carga)")
            else:
                st.latex(r"E = \frac{\sigma \cdot R}{\varepsilon_0 \cdot r}")
                campo = (sigma * 1e-6 * R_ext) / (epsilon_0 * r)
                st.success(f"Campo Eléctrico: {campo:.4e} N/C")

        elif geometria_gauss == "Cilindro Hueco Finito":
            st.latex(r"E \approx \frac{Q_{total}}{2\pi \varepsilon_0 \cdot r \cdot L}")
            q = st.number_input("Carga total en la superficie (Q) en µC:", value=4.0)
            L = st.number_input("Longitud (L) en m:", value=1.5)
            r = st.number_input("Punto de evaluación (r) en m:", value=0.5)
            campo = (q * 1e-6) / (2 * np.pi * epsilon_0 * r * L)
            st.success(f"Campo Eléctrico Intermedio: {campo:.4e} N/C")

        elif geometria_gauss == "Esfera Sólida (Simétrica)":
            rho = st.number_input("Densidad volumétrica (ρ) en µC/m³:", value=4.0)
            R = st.number_input("Radio de la esfera sólida (R) en m:", value=0.2)
            r = st.number_input("Punto de evaluación (r) en m:", value=0.1)
            rho_r = rho * 1e-6
            if r < R:
                st.latex(r"E = \frac{\rho \cdot r}{3\varepsilon_0}")
                campo = (rho_r * r) / (3 * epsilon_0)
            else:
                st.latex(r"E = \frac{\rho \cdot R^3}{3\varepsilon_0 \cdot r^2}")
                campo = (rho_r * (R**3)) / (3 * epsilon_0 * (r**2))
            st.success(f"Campo Eléctrico (E): {campo:.4e} N/C")

        elif geometria_gauss == "Esfera Hueca / Cascarón":
            Q = st.number_input("Carga distribuida total (Q) en µC:", value=3.0)
            R = st.number_input("Radio del cascarón (R) en m:", value=0.15)
            r = st.number_input("Punto de evaluación (r) en m:", value=0.2)
            if r < R:
                st.warning("E = 0 N/C (Región interna hueca libre de cargas netas)")
            else:
                st.latex(r"E = \frac{k \cdot Q}{r^2}")
                campo = (k_coulomb * Q * 1e-6) / (r**2)
                st.success(f"Campo Eléctrico (E): {campo:.4e} N/C")

    elif opcion == "Cálculo de Densidades de Carga":
        st.markdown('<p class="section-header">Cálculo de Densidades de Carga</p>', unsafe_allow_html=True)
        tipo_d = st.selectbox("Tipo de distribución:", ["Lineal (λ)", "Superficial / Areal (σ)", "Volumétrica (ρ)"])
        q = st.number_input("Carga total uniforme (Q) en µC:", value=10.0)
        
        if tipo_d == "Lineal (λ)":
            st.latex(r"\lambda = \frac{Q}{L}")
            L = st.number_input("Longitud (L) en metros:", min_value=0.01, value=2.0)
            st.info(f"Densidad Lineal Obtenida: {(q/L):.4f} µC/m")
        elif tipo_d == "Superficial / Areal (σ)":
            st.latex(r"\sigma = \frac{Q}{A}")
            A = st.number_input("Área superficial total (A) en m²:", min_value=0.01, value=4.0)
            st.info(f"Densidad Superficial: {(q/A):.4f} µC/m²")
        elif tipo_d == "Volumétrica (ρ)":
            st.latex(r"\rho = \frac{Q}{V}")
            V = st.number_input("Volumen total (V) en m³:", min_value=0.01, value=1.5)
            st.info(f"Densidad Volumétrica: {(q/V):.4f} µC/m³")

# --- ÁREA 3: POTENCIAL Y ENERGÍA POTENCIAL ---
elif area_principal == "Potencial y Energía Potencial":
    st.markdown('<p class="section-header">Potencial Eléctrico y Energía Potencial</p>', unsafe_allow_html=True)
    st.latex(r"V = k \cdot \frac{Q}{r} \quad | \quad U = k \cdot \frac{q_1 \cdot q_2}{r}")
    
    Q1 = st.number_input("Carga principal (q1) en µC:", value=5.0)
    Q2 = st.number_input("Carga de prueba (q2) en µC:", value=2.0)
    r = st.number_input("Distancia de separación (r) en m:", min_value=0.01, value=0.5)
    
    v_f = k_coulomb * (Q1 * 1e-6) / r
    u_f = k_coulomb * (Q1 * 1e-6 * Q2 * 1e-6) / r
    
    st.success(f"Potencial Eléctrico (V) en el punto: {v_f:.2f} Voltios (V)")
    st.info(f"Energía Potencial (U) del acoplamiento: {u_f:.4f} Julios (J)")

# --- ÁREA 4: MAGNETISMO ---
elif area_principal == "Magnetismo":
    st.markdown('<p class="section-header">Fenómenos Magnéticos</p>', unsafe_allow_html=True)
    st.code(" [ N ]====================[ S ] \n Líneas de Campo Externas: Norte (Salen) -> Sur (Entran)", language="text")

    if opcion == "Fuerza de Lorentz":
        st.latex(r"F = q \cdot v \cdot B \cdot \sin(\theta)")
        q = st.number_input("Carga (q) en µC:", value=1.0)
        v = st.number_input("Velocidad (v) en m/s:", value=1e5)
        b = st.number_input("Campo Magnético (B) en T:", value=0.5)
        ang = st.slider("Ángulo de ataque θ (grados):", 0, 180, 90)
        f_l = (q * 1e-6) * v * b * np.sin(np.radians(ang))
        st.success(f"Fuerza de Lorentz: {f_l:.4f} N")

    elif opcion == "Fuerza de Lorentz Generalizada":
        st.latex(r"\vec{F} = q(\vec{E} + \vec{v} \times \vec{B})")
        st.write("Representa la superposición de fuerzas cuando coexisten campos eléctricos y magnéticos concurrentes.")

    elif opcion == "Ley de Biot-Savart":
        st.latex(r"B = \frac{\mu_0 \cdot I}{2\pi \cdot r}")
        I = st.number_input("Corriente (I) en A:", value=10.0)
        r = st.number_input("Distancia perpendicular (r) en m:", min_value=0.01, value=0.05)
        b_biot = (mu_0 * I) / (2 * np.pi * r)
        st.success(f"Campo Magnético Calculado (B): {b_biot:.4e} T")

    elif opcion == "Ley de Ampère":
        st.write("""
        **¿Qué es una curva amperiana?** Es una trayectoria cerrada imaginaria bidimensional (un lazo línea). 
        Se elige de forma simétrica a la corriente de modo que el campo magnético ($B$) sea paralelo a la trayectoria en todo punto, reduciendo la integral de línea a un producto directo.
        """)
        st.latex(r"\oint \vec{B} \cdot d\vec{\ell} = \mu_0 \cdot I_{enc}")
        st.markdown(f"**Subsubmódulo de Cálculo: {geometria_ampere}**")
        
        if geometria_ampere == "Solenoide":
            st.code("  OOOOOOOOOOOOOOO (Espiras de corriente)\n -----------------  <- Campo Magnético B central\n  OOOOOOOOOOOOOOO", language="text")
            st.latex(r"B = \mu_0 \cdot n \cdot I \quad \text{donde } n = \frac{N}{L}")
            I = st.number_input("Corriente (I) en Amperios:", value=5.0)
            N = st.number_input("Número total de espiras (N):", min_value=1, value=500)
            L = st.number_input("Longitud del solenoide (L) en metros:", min_value=0.01, value=0.5)
            b_sol = mu_0 * (N / L) * I
            st.success(f"Campo Magnético en el interior: {b_sol:.4e} T")
            
        elif geometria_ampere == "Toroide":
            st.code("      / O O \\ \n    | O     O |  <- Anillo bobinado circular uniforme\n      \\ O O / ", language="text")
            st.latex(r"B = \frac{\mu_0 \cdot N \cdot I}{2\pi \cdot r}")
            I = st.number_input("Corriente (I) en Amperios:", value=4.0)
            N = st.number_input("Número total de vueltas (N):", min_value=1, value=300)
            r = st.number_input("Radio medio de evaluación (r) en metros:", min_value=0.01, value=0.12)
            b_tor = (mu_0 * N * I) / (2 * np.pi * r)
            st.success(f"Campo Magnético Toroidal: {b_tor:.4e} T")
            
        elif geometria_ampere == "Cilindro Conductor":
            st.latex(r"\text{Varía según el radio de la curva amperiana respecto a } R")
            I_total = st.number_input("Corriente Total del cilindro (I) en A:", value=12.0)
            R_cil = st.number_input("Radio real del cilindro (R) en m:", min_value=0.01, value=0.08)
            r = st.number_input("Radio de la trayectoria Amperiana (r) en m:", min_value=0.01, value=0.12)
            
            if r < R_cil:
                st.latex(r"r < R \rightarrow B = \frac{\mu_0 \cdot I \cdot r}{2\pi \cdot R^2}")
                b_cil = (mu_0 * I_total * r) / (2 * np.pi * (R_cil**2))
                zona = "Interior del conductor"
            else:
                st.latex(r"r \ge R \rightarrow B = \frac{\mu_0 \cdot I}{2\pi \cdot r}")
                b_cil = (mu_0 * I_total) / (2 * np.pi * r)
                zona = "Exterior del conductor"
                
            st.info(f"📍 Zona evaluada: {zona}")
            st.success(f"Campo Magnético (B): {b_cil:.4e} T")

# --- ÁREA 5: SELECTOR DE VELOCIDADES ---
elif area_principal == "Selector de Velocidades":
    st.markdown('<p class="section-header">Selector de Velocidades</p>', unsafe_allow_html=True)
    st.latex(r"v = \frac{E}{B}")
    E = st.number_input("Campo Eléctrico (E) en N/C:", value=2000.0)
    B = st.number_input("Campo Magnético (B) en T:", min_value=0.001, value=0.05)
    st.success(f"Velocidad de partículas equilibradas sin desvío (v): {(E / B):.2f} m/s")

# --- ÁREA 6: COMPLEMENTOS ---
elif area_principal == "Complementos":
    if opcion == "Documentales":
        st.markdown('<p class="section-header">Documentales de Soporte</p>', unsafe_allow_html=True)
        st.subheader("Los secretos de los rayos |Documental")
        st.write("Analiza de forma científica el comportamiento de las descargas atmosféricas y los campos eléctricos terrestres.")
        st.video("https://youtu.be/EtUX9pePn58?si=52P_MsD77gRao7Rr")

    elif opcion == "Aplicaciones Recomendadas":
        st.markdown('<p class="section-header">Software para Laboratorios de Física</p>', unsafe_allow_html=True)
        
        st.subheader("📱 Phyphox")
        st.write("""
        **Descripción:** Transforma tu teléfono inteligente en un laboratorio físico móvil. Utiliza los sensores internos del dispositivo 
        (magnetómetro, acelerómetro, giroscopio) para capturar datos en tiempo real. Es ideal para medir la intensidad del campo magnético local 
        e inducido en experimentos caseros de electromagnetismo.
        """)
        
        st.markdown("---")
        
        st.subheader("💻 Tracker")
        st.write("""
        **Descripción:** Herramienta de modelado y análisis de video de código abierto basada en la suite Open Source Physics. 
        Permite realizar un seguimiento preciso de objetos en movimiento, analizar trayectorias de partículas cargadas en campos uniformes 
        y extraer ecuaciones empíricas mediante cinemática digital estructurada.
        """)

# PIE DE PÁGINA
st.markdown("---")
st.caption("© 2026 - WONDER PHYSICS SIMULATOR desarrollado por estudiantes de la Universidad de Cuenca para la materia de Lenguajes de la Programación.")