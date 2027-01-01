# Controlador de Gestos para Chrome Dino

Aplicación de visión por computador en tiempo real desarrollada en Python que permite controlar el juego del dinosaurio de Chrome mediante gestos de la mano capturados con una webcam (o desde un archivo de vídeo para pruebas).

El proyecto forma parte del Trabajo Final de la Microcredencial en Visión por Computador (Universidad de Huelva).

## Características principales

- Detección y seguimiento en tiempo real de los 21 puntos clave (landmarks) de la mano mediante la API HandLandmarker de MediaPipe en modo VIDEO.
- Descarga automática del modelo hand_landmarker.task en la primera ejecución si no está presente.
- Calibración inicial durante 30 fotogramas con la mano abierta (mediana de la distancia muñeca–base del corazón).
- Reconocimiento de 4 gestos mediante reglas geométricas (distancias euclidianas y ángulos articulares con NumPy).
- Filtro de estabilidad temporal con cola de 4 fotogramas consecutivos para evitar parpadeos y falsos positivos.
- Simulación de pulsaciones de teclado a nivel de sistema operativo mediante PyAutoGUI con latencia mínima.
- Interfaz visual (HUD) en OpenCV con el esqueleto de la mano, el gesto activo, la acción de teclado y los controles de la ventana.

## Estructura del proyecto

```text
ControladorGestosDino/
├── src/
│   ├── __init__.py
│   ├── config.py             # Constantes, parámetros de MediaPipe, colores y mapeo de gestos
│   ├── detector_mano.py      # Wrapper de MediaPipe HandLandmarker (array 21x2 en píxeles)
│   ├── calibracion.py        # Postura neutra y escala de referencia de la palma
│   ├── reconocedor.py        # Lógica geométrica y filtro de estabilidad (deque)
│   ├── controlador_juego.py  # Envío de pulsaciones de teclado con PyAutoGUI
│   └── visualizacion.py      # HUD y dibujado en OpenCV
├── main.py                   # Bucle principal (lectura de webcam o vídeo)
├── requirements.txt          # Dependencias del proyecto
├── .gitignore
└── README.md
