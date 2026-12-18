
import pyautogui
import time

# Move lentamente para o canto superior esquerdo
pyautogui.moveTo(0, 0, duration=5)

# Move 200 pixels para a direita e 100 para baixo
pyautogui.moveRel(200, 100, duration=1)

# Clica na posição final
pyautogui.click()

print("Movimento concluído!")
