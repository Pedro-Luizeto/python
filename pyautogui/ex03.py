from time import sleep
import pyautogui
import keyboard

#print = pyautogui.screenshot('print_automacao.png')
#Point(x=225, y=290)
print(pyautogui.position())

pyautogui.moveTo(225, 290)
pyautogui.click(225, 290, duration=0.2)
keyboard.press('delete')