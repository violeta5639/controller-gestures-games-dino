from collections import deque

import numpy as np

from src.config import (
    FRAMES_ESTABILIDAD,
    GESTO_BAJA,
    GESTO_NEUTRO,
    GESTO_REINICIAR,
    GESTO_SALTA,
)


#calcula el angulo (en grados) en el vértice b formado por los puntos a-b-c
def calcular_angulo(a, b, c):
    v1 = a - b
    v2 = c - b
    n1 = np.linalg.norm(v1)
    n2 = np.linalg.norm(v2)
    if n1 < 1e-6 or n2 < 1e-6:
        return 0.0
    coseno = np.clip(np.dot(v1, v2) / (n1 * n2), -1.0, 1.0)
    return float(np.degrees(np.arccos(coseno)))


#clasifica los 4 gestos del dinosaurio de Chrome a partir de los 21 landmarks.
class ReconocedorGestos:
    def __init__(self, frames_estabilidad=FRAMES_ESTABILIDAD):
        self.historial = deque(maxlen=frames_estabilidad)
        self.gesto_actual = None

    #devuelve una lista de 5 booleanos, uno por dedo
    def dedos_extendidos(self, lm):
        muneca = lm[0]

        #pulgar: se compara la distancia de la punta al nudillo del meñique (del 4 al 17)
        #con la articulación anterior (3 al 17)
        pulgar = np.linalg.norm(lm[4] - lm[17]) > np.linalg.norm(lm[3] - lm[17]) * 1.1

        dedos = [pulgar]
        #indice (8,6,5), corazón (12,10,9), anular (16,14,13), meñique (20,18,17)
        pares = [(8, 6, 5), (12, 10, 9), (16, 14, 13), (20, 18, 17)]
        for tip, pip, mcp in pares:
            mas_lejos = np.linalg.norm(lm[tip] - muneca) > np.linalg.norm(lm[pip] - muneca) * 1.08
            angulo = calcular_angulo(lm[mcp], lm[pip], lm[tip])
            dedos.append(bool(mas_lejos and angulo > 140))

        return dedos

    #recibe landmarks (21x2) y opcionalmente la escala de calibración.
    #devuelve el nombre del gesto estabilizado o None.
    def reconocer(self, landmarks, escala_referencia=None):
        if landmarks is None:
            self.historial.clear()
            self.gesto_actual = None
            return None

        dedos = self.dedos_extendidos(landmarks)
        total = sum(dedos)

        if total == 5:
            gesto = GESTO_NEUTRO
        elif dedos == [False, True, False, False, False]:
            gesto = GESTO_REINICIAR
        elif total == 1 or total == 0:
            gesto = GESTO_SALTA
        elif dedos == [False, True, True, False, False]:
            gesto = GESTO_BAJA
        else:
            gesto = None

        self.historial.append(gesto)
        if len(self.historial) == self.historial.maxlen and all(g == gesto for g in self.historial):
            self.gesto_actual = gesto

        return self.gesto_actual