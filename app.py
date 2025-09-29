import streamlit as st
import streamlit.components.v1 as components

# --- Configuración de la Página ---
st.set_page_config(
    page_title="Pong wars!",
    page_icon="⚫",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- Estilo de Streamlit ---
# Oculta el menú y el pie de página por defecto
estilo_oculto = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
</style>
"""
st.markdown(estilo_oculto, unsafe_allow_html=True)

# --- Código HTML/CSS/JavaScript Modificado y Localizado ---
html_juego = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Guerra de Pong</title>
    <style>
      /* Estilos para el entorno Streamlit */
      body {
        margin: 0;
        padding: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        background: none;
        font-family: sans-serif;
      }

      #contenedor-juego {
        display: flex;
        align-items: center;
        flex-direction: column;
        width: 100%;
        max-width: 600px;
        margin: auto;
      }

      canvas {
        display: block;
        border-radius: 4px;
        overflow: hidden;
        width: 100%;
        height: auto;
        aspect-ratio: 1 / 1;
        box-shadow: 0 0 20px rgba(0, 0, 0, 0.2);
        background-color: #D9E8E3;
      }

      #marcador {
        font-family: monospace;
        margin-top: 20px;
        font-size: 1.2em;
        color: #172B36;
        font-weight: bold;
      }

      #pie-de-pagina {
        text-align: center;
        line-height: 1.5;
        font-family: monospace;
        margin-top: 15px;
        font-size: 0.8em;
      }

      #pie-de-pagina a {
        color: #172B36;
        text-decoration: none;
      }
    </style>
</head>

<body>
    <div id="contenedor-juego">
      <canvas id="lienzoPong" width="600" height="600"></canvas>
      <div id="marcador"></div>
      <p id="pie-de-pagina">
        Adaptación para Streamlit
      </p>
    </div>

    <script>
      // Paleta de colores basada en Mindful Palette
      const paletaColores = {
        PolvoArtico: "#F1F6F4",
        MentaMistica: "#D9E8E3",
        Forsythia: "#FFC801",
        AzafranProfundo: "#FF9932",
        ExpedicionNocturna: "#114C5A",
        NoirOceanico: "#172B36",
      };

      const lienzo = document.getElementById("lienzoPong");
      const ctx = lienzo.getContext("2d");
      const elementoMarcador = document.getElementById("marcador");

      // Definición de constantes del juego
      const COLOR_DIA = paletaColores.MentaMistica;
      const COLOR_BOLA_DIA = paletaColores.ExpedicionNocturna;
      const COLOR_NOCHE = paletaColores.ExpedicionNocturna;
      const COLOR_BOLA_NOCHE = paletaColores.MentaMistica;
      const TAMANO_CUADRO = 25;
      const VELOCIDAD_MINIMA = 5;
      const VELOCIDAD_MAXIMA = 10;

      const numCuadrosX = lienzo.width / TAMANO_CUADRO;
      const numCuadrosY = lienzo.height / TAMANO_CUADRO;

      let puntuacionDia = 0;
      let puntuacionNoche = 0;

      const cuadros = [];

      // Llenar el tablero: mitad día, mitad noche
      for (let i = 0; i < numCuadrosX; i++) {
        cuadros[i] = [];
        for (let j = 0; j < numCuadrosY; j++) {
          cuadros[i][j] = i < numCuadrosX / 2 ? COLOR_DIA : COLOR_NOCHE;
        }
      }

      const bolas = [
        {
          x: lienzo.width / 4,
          y: lienzo.height / 2,
          dx: 8,
          dy: -8,
          colorReverso: COLOR_DIA,
          colorBola: COLOR_BOLA_DIA,
        },
        {
          x: (lienzo.width / 4) * 3,
          y: lienzo.height / 2,
          dx: -8,
          dy: 8,
          colorReverso: COLOR_NOCHE,
          colorBola: COLOR_BOLA_NOCHE,
        },
      ];

      let iteracion = 0;

      function dibujarBola(bola) {
        ctx.beginPath();
        ctx.arc(bola.x, bola.y, TAMANO_CUADRO / 2, 0, Math.PI * 2, false);
        ctx.fillStyle = bola.colorBola;
        ctx.fill();
        ctx.closePath();
      }

      function dibujarCuadros() {
        puntuacionDia = 0;
        puntuacionNoche = 0;

        for (let i = 0; i < numCuadrosX; i++) {
          for (let j = 0; j < numCuadrosY; j++) {
            ctx.fillStyle = cuadros[i][j];
            ctx.fillRect(i * TAMANO_CUADRO, j * TAMANO_CUADRO, TAMANO_CUADRO, TAMANO_CUADRO);

            // Actualizar puntuaciones
            if (cuadros[i][j] === COLOR_DIA) puntuacionDia++;
            if (cuadros[i][j] === COLOR_NOCHE) puntuacionNoche++;
          }
        }
      }

      function verificarColisionCuadro(bola) {
        // Comprobar múltiples puntos alrededor de la circunferencia
        for (let angulo = 0; angulo < Math.PI * 2; angulo += Math.PI / 4) {
          const comprobarX = bola.x + Math.cos(angulo) * (TAMANO_CUADRO / 2);
          const comprobarY = bola.y + Math.sin(angulo) * (TAMANO_CUADRO / 2);

          const i = Math.floor(comprobarX / TAMANO_CUADRO);
          const j = Math.floor(comprobarY / TAMANO_CUADRO);

          if (i >= 0 && i < numCuadrosX && j >= 0 && j < numCuadrosY) {
            if (cuadros[i][j] !== bola.colorReverso) {
              // ¡Cuadrado golpeado! Actualizar color del cuadro
              cuadros[i][j] = bola.colorReverso;

              // Determinar rebote
              if (Math.abs(Math.cos(angulo)) > Math.abs(Math.sin(angulo))) {
                bola.dx = -bola.dx;
              } else {
                bola.dy = -bola.dy;
              }
            }
          }
        }
      }

      function verificarColisionLimite(bola) {
        if (bola.x + bola.dx > lienzo.width - TAMANO_CUADRO / 2 || bola.x + bola.dx < TAMANO_CUADRO / 2) {
          bola.dx = -bola.dx;
        }
        if (bola.y + bola.dy > lienzo.height - TAMANO_CUADRO / 2 || bola.y + bola.dy < TAMANO_CUADRO / 2) {
          bola.dy = -bola.dy;
        }
      }

      function agregarAleatoriedad(bola) {
        // Pequeños ajustes aleatorios a la dirección
        bola.dx += Math.random() * 0.02 - 0.01;
        bola.dy += Math.random() * 0.02 - 0.01;

        // Limitar la velocidad
        bola.dx = Math.min(Math.max(bola.dx, -VELOCIDAD_MAXIMA), VELOCIDAD_MAXIMA);
        bola.dy = Math.min(Math.max(bola.dy, -VELOCIDAD_MAXIMA), VELOCIDAD_MAXIMA);

        // Asegurar una velocidad mínima
        if (Math.abs(bola.dx) < VELOCIDAD_MINIMA) bola.dx = bola.dx > 0 ? VELOCIDAD_MINIMA : -VELOCIDAD_MINIMA;
        if (Math.abs(bola.dy) < VELOCIDAD_MINIMA) bola.dy = bola.dy > 0 ? VELOCIDAD_MINIMA : -VELOCIDAD_MINIMA;
      }

      function buclePrincipal() {
        ctx.clearRect(0, 0, lienzo.width, lienzo.height);
        dibujarCuadros();

        elementoMarcador.textContent = `DÍA: ${puntuacionDia} | NOCHE: ${puntuacionNoche}`;

        bolas.forEach((bola) => {
          dibujarBola(bola);
          verificarColisionCuadro(bola);
          verificarColisionLimite(bola);
          bola.x += bola.dx;
          bola.y += bola.dy;

          agregarAleatoriedad(bola);
        });

        iteracion++;
      }

      const TASA_FOTOGRAMAS = 60;
      setInterval(buclePrincipal, 1000 / TASA_FOTOGRAMAS);
    </script>
</body>
</html>
"""

# --- Componente Streamlit ---
st.title("⚫ Pong war")
st.markdown("¡La eterna lucha por el territorio! Este juego de Pong Wars ha sido modificado y traducido para ser incrustado y ejecutado en Streamlit.")

# Muestra el juego
components.html(
    html_juego,
    height=680,
    scrolling=False
)

st.markdown(
    """
    ---
    Idea original de Koen van Gilst 
    """
)