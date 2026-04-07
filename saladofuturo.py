import pyautogui as guy 
import time

guy.FAILSAFE = True

guy.press('win')
guy.write("chrome")
guy.press('enter')
guy.click(676, 566)
time.sleep(3)
guy.click(button='left')

time.sleep(5)
guy.click(1289, 617)
time.sleep(2)
guy.click(button='left')
time.sleep(7)
guy.click(button='left')
guy.write('109361893')

time.sleep(0.5)
guy.click(1650, 633)
guy.click(button='left')
guy.write('0')
0
time.sleep(0.5)
guy.click(1709, 800)
guy.click(button='left')
guy.write('Ii123456@')

time.sleep(0.5)
guy.click(1709, 960)


