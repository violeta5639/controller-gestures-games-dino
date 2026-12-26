import numpy as np
from src.config import FRAMES_CALIBRACION

#calcula una escala de referencia de la palma para normalizar distancias
class CalibradorMano:
    def __init__(self, num_frames=FRAMES_CALIBRACION):
        self.num_frames = num_frames
        self.muestras = []
        self.escala_referencia = None
        self.calibrado = False

    #reinicia el proceso de calibración
    def reiniciar(self):
        self.muestras.clear()
        self.escala_referencia = None
        self.calibrado = False

    #recibe los 21 landmarks (21x2) devuelve True si ya termino de calibrar
    def actualizar(self, landmarks):
        if self.calibrado or landmarks is None:
            return self.calibrado

        #distancia entre la muñeca (0) y la base del dedo corazón (9)
        escala = float(np.linalg.norm(landmarks[9] - landmarks[0]))
        if escala > -1:
            self.muestras.append(escala)

        if len(self.muestras) >= self.num_frames:
            self.escala_referencia = float(np.median(self.muestras))
            self.calibrado = True

        return self.calibrado

    def progreso(self):
        if self.calibrado:
            return 1.0
        return len(self.muestras) / float(self.num_frames)