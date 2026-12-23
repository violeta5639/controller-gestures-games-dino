import cv2
from src.config import COLOR_ERROR, COLOR_OK

#escribe varias lineas de texto sobre la imagen
def put_lines(img, lines, origin=(10, 25), step=25, color=COLOR_OK):
    x, y = origin
    for i, text in enumerate(lines):
        cv2.putText(
            img, text, (x, y + step * i),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)


#dibuja el estado actual de la detección y la ayuda de teclas
def draw_hud(canvas, mano_detectada, gesto=None, accion=None):
    put_lines(canvas, ["Espacio para pausar - Escape para salir"], origin=(10, 25), color=COLOR_OK)

    if mano_detectada:
        lineas = ["Mano detectada"]

        #PARA CUANDO ACABE DE RECONOCER GESTOS ACTUALIZO EL TEXTO
        if gesto is not None:
            lineas.append(f"Gesto: {gesto}")
        if accion is not None:
            lineas.append(f"Accion: {accion}")
        put_lines(canvas, lineas, origin=(10, 55), color=COLOR_OK)
    else:
        put_lines(canvas, ["Sin mano"], origin=(10, 55), color=COLOR_ERROR)