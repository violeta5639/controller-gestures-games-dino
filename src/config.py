WINDOW_NAME = "Controlador Gestos - Dino"

#parametros de MediaPipe Hands
MAX_MANOS = 1
CONF_DETECCION = 0.7
CONF_SEGUIMIENTO = 0.7

#teclas para salir de la camara o pausar la camara
KEY_ESC = 27
KEY_SPACE = ord("p")
KEY_CALIBRAR = ord("c")  #tecla para calibrar la cam

#colores
COLOR_OK = (0, 255, 0)
COLOR_ERROR = (0, 0, 255)
COLOR_AVISO = (255, 0, 0)

#Reconocimiento de gestos
FRAMES_ESTABILIDAD = 4  #fotogramas seguidos para confirmar un gesto
FRAMES_CALIBRACION = 30  #fotogramas para calcular el tamaño de referencia

#mapeo de gestos a teclas para el dinosaurio
GESTO_SALTA = "PUNO"
GESTO_BAJA = "V"
GESTO_NEUTRO = "MANO_ABIERTA"
GESTO_REINICIAR = "INDICE"