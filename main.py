import sys
import cv2
from src.calibracion import CalibradorMano
from src.config import (
    COLOR_AVISO,
    COLOR_OK,
    CONF_DETECCION,
    CONF_SEGUIMIENTO,
    KEY_CALIBRAR,
    KEY_ESC,
    KEY_SPACE,
    MAX_MANOS,
    WINDOW_NAME,
)
from src.controlador_juego import ControladorJuego
from src.detector_mano import DetectorMano
from src.reconocedor import ReconocedorGestos
from src.visualizacion import draw_hud, put_lines

#leer parametros
source = sys.argv[1] if len(sys.argv) == 2 else "0"

#abrir la webcam
cap = cv2.VideoCapture(int(source) if source.isdigit() else source)
if not cap.isOpened():
    print(f"Cannot open {source}", file=sys.stderr)
    sys.exit(-1)

#creamos los modulos
detector = DetectorMano(MAX_MANOS, CONF_DETECCION, CONF_SEGUIMIENTO)
calibrador = CalibradorMano()
reconocedor = ReconocedorGestos()
controlador = ControladorJuego()


#procesamos por frame
while True:
    ok, frame = cap.read()
    if not ok:
        break

    #efecto espejo por si viene de la webcam
    if source.isdigit():
        frame = cv2.flip(frame, 1)

    #copia de la imagen para dibujar encima
    canvas = frame.copy()

    #detectamos los 21 puntos de la mano
    canvas, landmarks = detector.procesar(canvas, dibujar=True)

    gesto = None
    accion = None

    #calibracion inicial o reconocimiento y control
    if landmarks is not None:
        if not calibrador.calibrado:
            calibrador.actualizar(landmarks)
            porcentaje = int(calibrador.progreso() * 100)
            put_lines(
                canvas,
                [f"Calibrando {porcentaje}% (manten la mano abierta)"],
                origin=(10, 85),
                color=COLOR_AVISO,
            )
        else:
            gesto = reconocedor.reconocer(landmarks, calibrador.escala_referencia)
            accion = controlador.ejecutar(gesto)
    else:
        reconocedor.reconocer(None)
        controlador.liberar()

    #dibujamos los puntos en pantalla
    draw_hud(canvas, landmarks is not None, gesto=gesto, accion=accion)
    put_lines(canvas, ["c recalibrar"], origin=(10, 140), color=COLOR_OK)

    #mostramos imagen
    cv2.imshow(WINDOW_NAME, canvas)
    key = cv2.waitKey(30) & 0xFF
    if key == KEY_ESC:
        break
    if key == KEY_SPACE:
        cv2.waitKey(0)
    if key == KEY_CALIBRAR:
        calibrador.reiniciar()
        controlador.liberar()


#liberamos recursos
controlador.liberar()
cap.release()
cv2.destroyAllWindows()