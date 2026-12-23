import os
import urllib.request

import cv2
import mediapipe as mp
import numpy as np

MODEL_URL = ("https://storage.googleapis.com/mediapipe-models/" 
             "hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task")
MODEL_PATH = "hand_landmarker.task"

#conexiones de los 21 puntos de la mano para dibujarlos con el OpenCV
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),        #pulgar
    (0, 5), (5, 6), (6, 7), (7, 8),        #indice
    (5, 9), (9, 10), (10, 11), (11, 12),   #corazón
    (9, 13), (13, 14), (14, 15), (15, 16), #anular
    (13, 17), (17, 18), (18, 19), (19, 20), #meñique
    (0, 17),                               #base de la palma
]


#detecta la mano con MediaPipe y devuelve sus 21 puntos clave en píxeles
class DetectorMano:
    def __init__(self, max_manos=1, conf_deteccion=0.7, conf_seguimiento=0.7):
        if not os.path.exists(MODEL_PATH):
            print(f"Descargando modelo {MODEL_PATH}...")
            urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)

        BaseOptions = mp.tasks.BaseOptions
        HandLandmarker = mp.tasks.vision.HandLandmarker
        HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        VisionRunningMode = mp.tasks.vision.RunningMode

        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=MODEL_PATH),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=max_manos,
            min_hand_detection_confidence=conf_deteccion,
            min_hand_presence_confidence=conf_deteccion,
            min_tracking_confidence=conf_seguimiento,
        )
        self.landmarker = HandLandmarker.create_from_options(options)
        self.timestamp_ms = 0

    #recibe un frame BGR de OpenCV y devuelve (frame, landmarks) array 21 x 2 float32 en píxeles, o None si no hay mano
    def procesar(self, frame, dibujar=True):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

        #creo un timestamp que crece pq la api me la pide para video
        self.timestamp_ms += 33
        resultados = self.landmarker.detect_for_video(mp_image, self.timestamp_ms)

        #por si no detecta mano devuelvo nada
        if not resultados.hand_landmarks:
            return frame, None

        mano = resultados.hand_landmarks[0]
        h, w = frame.shape[:2]
        landmarks = np.array([(lm.x * w, lm.y * h) for lm in mano], np.float32)

        #para dibujar los puntos que nos da
        if dibujar:
            for a, b in HAND_CONNECTIONS:
                p1 = (int(landmarks[a, 0]), int(landmarks[a, 1]))
                p2 = (int(landmarks[b, 0]), int(landmarks[b, 1]))
                cv2.line(frame, p1, p2, (0, 255, 0), 2, cv2.LINE_AA)
            for x, y in landmarks:
                cv2.circle(frame, (int(x), int(y)), 4, (0, 0, 255), cv2.FILLED)

        return frame, landmarks