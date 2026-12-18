from time import sleep
import pyautogui
import keyboard
#Point(x=1118, y=1058)

pyautogui.moveTo(1118, 1058)
pyautogui.doubleClick(1118, 1058, duration=0.6)
sleep(3)

keyboard.write('Relátorio iniciado!', delay=0.2)
keyboard.write('Este e um teste do Pyautogui.', delay=0.2)

keyboard.press_and_release('ctrl + s')
