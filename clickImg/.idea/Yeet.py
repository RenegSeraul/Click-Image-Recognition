import time
import keyboard
import pyautogui
import win32api
import win32con
#from PIL import Image
time.sleep(6)

## -- Below Tests on Opening Images Run --
# im = Image.open(r"exclamation.PNG")
# im.show()


### ---- Main Program -----

## <editor-fold desc="—— Decorator ——">
### --- BELOW IS A "Decorator" AKA it runs after the last function call yes---
def run_before(lastfunc, *args1, **kwargs1):
    def run(func):
        def wrapped_func(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
            except:
                result = None
            finally:
                lastfunc(*args1, **kwargs1)
                return result
        return wrapped_func
    return run
## </editor-fold>

## <editor-fold desc="—— Arcane Odyssey ——">
# pyautogui.useImageNotFoundException()
# numRetry = 0
# def CaughtClick():
#     try:
#         caught1 = pyautogui.locateCenterOnScreen('caught.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.6)
#         junk1 = pyautogui.locateCenterOnScreen('junk.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.6)
#         treasure1 = pyautogui.locateCenterOnScreen('treasure.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.6)
#         if caught1 or junk1 or treasure1 is not None:
#             print("Fishing Complete!! Retrying!\n")
#             pyautogui.click()
#             time.sleep(6)
#     except pyautogui.ImageNotFoundException:
#         print("Waiting on hooking something...")
#         global numRetry
#         if numRetry >= 125:
#             print("Restarting ROD!")
#             pyautogui.click()
#             numRetry = 0
#
# @run_before(CaughtClick)
# def PostClick():
#     for i in range(35):
#         time.sleep(0.2)
#         try:
#             # -- Square Screen  --
#             caught = pyautogui.locateCenterOnScreen('caught.PNG', grayscale=False, confidence=0.6)
#             junk = pyautogui.locateCenterOnScreen('junk.PNG', grayscale=False, confidence=0.7)
#             treasure = pyautogui.locateCenterOnScreen('treasure.PNG', grayscale=False, confidence=0.7)
#
#             # -- Full Screen  --
#             #caught = pyautogui.locateCenterOnScreen('caughtWrd.PNG', region=(0, 0, 436, 622), grayscale=False, confidence=0.6)
#             #caughtFS = pyautogui.locateCenterOnScreen('caughtFS.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.6)
#             #treasureFS = pyautogui.locateCenterOnScreen('treasureFS.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.7)
#             #if caught or junk or treasure or caughtFS or treasureFS or caughtWrd is not None:
#             if caught or junk or treasure is not None:
#                 print("\n\nCaught it!\n\n")
#                 time.sleep(6)
#                 pyautogui.click()
#                 return
#         except pyautogui.ImageNotFoundException:
#             print(f"No Notification. Reeling! {i} -----")
#             pyautogui.click()
#             time.sleep(0.5)
#
#
#
#
# @run_before(PostClick)
# def click():
#     global numRetry
#     numRetry = 0
#     win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0)
#     win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0)
#     time.sleep(0.4)
#
#
#
#
#
#
# while not keyboard.is_pressed('q'):
#     numRetry += 1
#     ## -- Wit Try-Catch --
#     try:
#         start = pyautogui.locateCenterOnScreen('exclamation.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.6)
#         print("Image Found!")
#         pyautogui.moveTo(start)
#         click()
#     except pyautogui.ImageNotFoundException:
#         print(f"Image not found! {numRetry}")
#         CaughtClick()

# </editor-fold>

## <editor-fold desc="—— Primordial Arts ——">
# pyautogui.useImageNotFoundException()
# numRetry = 0
# 
# # -- function for clicking indefinitely --
# def click():
#     numRetry = 0
#     for i in range(15):
#         win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0)
#         win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0)
#         time.sleep(0.1)
# 
# # -- function for click-once spinning --
# def clickeroo():
#     try:
#         spin = pyautogui.locateCenterOnScreen('PrimordialArts/spin.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.6)
#         if spin is not None:
#             print(f"Spinning! {++numRetry}")
#             ++numRetry
#             time.sleep(0.1)
#             pyautogui.moveTo(spin)
#             click()
#     except pyautogui.ImageNotFoundException:
#         print("No Spin detected!")
# 
# 
# # -- function for clicking of main image onscreen --
# while not keyboard.is_pressed('q'):
#     numRetry += 1
#     try:
#         legendary = pyautogui.locateCenterOnScreen('PrimordialArts/Legendary.PNG', region=(0, 0, 1365, 767), grayscale=False,confidence=0.6)
#         yes = pyautogui.locateCenterOnScreen('PrimordialArts/yes.PNG', region=(0, 0, 1365, 767), grayscale=False, confidence=0.6)
# 
#         # Legendary found
#         if legendary is not None:
#             print("\n\nLegendary found!\n\n")
#             numRetry = 0
#             time.sleep(0.2)
#             pyautogui.moveTo(legendary)
#             pyautogui.moveTo(yes)
#             click()
# 
#     except pyautogui.ImageNotFoundException:
#         clickeroo()

## </editor-fold>



## <editor-fold desc="—— Clover Retribution ——">

# pyautogui.useImageNotFoundException()
# numRetry = 0
#  
# # -- function for clicking indefinitely --
# def click():
#      numRetry = 0
#      for i in range(15):
#          win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0)
#          win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0)
#          time.sleep(0.1)
#  
# # -- function for click-once spinning --
# def clickeroo():
#      try:
#          spin = pyautogui.locateCenterOnScreen('CloverRetribu/regularclover.PNG', region=(0, 0, 1920, 1080), grayscale=False, confidence=0.5)
#          if spin is not None:
#              print(f"Clicking Clovers! {++numRetry}")
#              ++numRetry
#              time.sleep(0.1)
#              pyautogui.moveTo(spin)
#              click()
#      except pyautogui.ImageNotFoundException:
#          print("No Clover detected!")
#  
#  
# # -- function for clicking of main image onscreen --
# while not keyboard.is_pressed('q'):
#      numRetry += 1
#      try:
#          legendary = pyautogui.locateCenterOnScreen('CloverRetribu/goldclover.PNG', region=(0, 0, 1920, 1080), grayscale=False,confidence=0.5)
#          yes = pyautogui.locateCenterOnScreen('CloverRetribu/silverclover.PNG', region=(0, 0, 1920, 1080), grayscale=False, confidence=0.5)
#  
#          # Legendary found
#          if legendary or yes is not None:
#              print("\n\nGold or silver found!\n\n")
#              numRetry = 0
#              time.sleep(0.2)
#              pyautogui.moveTo(legendary)
#              pyautogui.moveTo(yes)
#              click()
#  
#      except pyautogui.ImageNotFoundException:
#          clickeroo()

## </editor-fold>




### ---- Below is a failed attempt idk ----

    ## -- No Try-Catch --
    # start = pyautogui.locateCenterOnScreen('exclamation.PNG', region=(0, 0, 1365, 767), grayscale=True, confidence=0.7)
    # if start is not None:
    #     print("Image Found!")
    #     pyautogui.moveTo(start)  # Moves the mouse to the coordinates of the image
    #     #click()
    # else:
    #     print("Image not found!")

