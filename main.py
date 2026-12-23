import sys
import cv2
from src.config import (
    CONF_DETECCION,
    CONF_SEGUIMIENTO,
    KEY_ESC,
    KEY_SPACE,
    MAX_MANOS,
    WINDOW_NAME,
)
from src.detector_mano import DetectorMano
from src.visualizacion import draw_hud

#leer parametros
source = sys.argv[1] if len(sys.argv) == 2 else "0"

#abrir la webcam
cap = cv2.VideoCapture(int(source) if source.isdigit() else source)
if not cap.isOpened():
    print(f"Cannot open {source}", file=sys.stderr)
    sys.exit(-1)

#creamos el detector de mano
detector = DetectorMano(MAX_MANOS, CONF_DETECCION, CONF_SEGUIMIENTO)


#### 4. PROCESAMOS CADA FRAME
while True:
    ok, frame = cap.read()
    if not ok:
        break

    # Efecto espejo si viene de la webcam
    if source.isdigit():
        frame = cv2.flip(frame, 1)

    # Copia de la imagen para dibujar encima
    canvas = frame.copy()

    # 4.1 DETECTAMOS LOS 21 PUNTOS DE LA MANO
    canvas, landmarks = detector.procesar(canvas, dibujar=True)

    # 4.2 DIBUJAMOS INFORMACION EN PANTALLA
    draw_hud(canvas, landmarks is not None)

    # 4.3 MOSTRAMOS IMAGEN
    cv2.imshow(WINDOW_NAME, canvas)
    key = cv2.waitKey(30) & 0xFF
    if key == KEY_ESC:
        break
    if key == KEY_SPACE:
        cv2.waitKey(0)


#### 5. LIBERAMOS RECURSOS
cap.release()
cv2.destroyAllWindows()