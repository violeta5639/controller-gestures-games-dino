import pyautogui

from src.config import (
    GESTO_BAJA,
    GESTO_NEUTRO,
    GESTO_REINICIAR,
    GESTO_SALTA,
)

#evitamos pausas innecesarias entre pulsaciones
pyautogui.PAUSE = 0


#enviamos la tecla pulsada al navegador según el gesto detectado.
class ControladorJuego:
    def __init__(self):
        self.gesto_anterior = None
        self.agachado = False

    #ejecuta la acción correspondiente al gesto y devuelve un texto de lo q esta haciendo
    def ejecutar(self, gesto):
        accion = "NINGUNA"

        #soltar flecha abajo si cambiamos de gesto
        if gesto != GESTO_BAJA and self.agachado:
            pyautogui.keyUp("down")
            self.agachado = False

        if gesto == GESTO_SALTA:
            if self.gesto_anterior != GESTO_SALTA:
                pyautogui.press("space")
            accion = "SALTAR (space)"
        elif gesto == GESTO_BAJA:
            if not self.agachado:
                pyautogui.keyDown("down")
                self.agachado = True
            accion = "BAJAR (down)"
        elif gesto == GESTO_REINICIAR:
            if self.gesto_anterior != GESTO_REINICIAR:
                pyautogui.press("space")
            accion = "REINICIAR (space)"
        elif gesto == GESTO_NEUTRO:
            accion = "NEUTRO (correr)"

        self.gesto_anterior = gesto
        return accion

    #asegura que no se quede ninguna tecla pulsada al cerrar
    def liberar(self):
        if self.agachado:
            pyautogui.keyUp("down")
            self.agachado = False