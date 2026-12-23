import easyocr
import pyautogui
import cv2
import numpy as np
import time
import sys
import re


reader = easyocr.Reader(['en'])

REGION = (885, 129, 963, 775)

def nte_game_update():
    target_word = "Play"


    print(f"Scanning screen for: target word...")


    screenshot = pyautogui.screenshot(region=REGION)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)


    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
 
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2) + REGION[0]
            center_y = int((bbox[0][1] + bbox[2][1]) / 2) + REGION[1]
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() 
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")
           


def nte_game_update_resume():
    target_word = "Confirm"


    print(f"Scanning screen for: target word...")


    screenshot = pyautogui.screenshot(region=REGION)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)


    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
 
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2) + REGION[0]
            center_y = int((bbox[0][1] + bbox[2][1]) / 2) + REGION[1]
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() 
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")





def nte_game_update_fail():
    target_word = "Retry"


    print(f"Scanning screen for: target word...")

 
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)


    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
 
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  
            center_x = int((bbox[0][0] + bbox[2][0]) / 2)
            center_y = int((bbox[0][1] + bbox[2][1]) / 2)
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() 
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")



def nte_game_update_logic():
    target_word = "login"
    pattern = re.escape(target_word).replace(r'\ ', r'\s+')


    print(f"Scanning screen for: target word...")

 
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)


    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:

        if re.search(pattern, text, re.IGNORECASE):
            center_x = int((bbox[0][0] + bbox[2][0]) / 2)
            center_y = int((bbox[0][1] + bbox[2][1]) / 2)
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            time.sleep(2)
            sys.exit()
            
    if not found:
        time.sleep(2)

            
 
            

    if not found:
        print(f"Could not find target word, probably updated")
        
   
   
    target_word = "Start"


    print(f"Scanning screen for: target word...")

 
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)


    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:

        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  
            center_x = int((bbox[0][0] + bbox[2][0]) / 2)
            center_y = int((bbox[0][1] + bbox[2][1]) / 2)
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            time.sleep(2)
            sys.exit()
            
    if not found:
        nte_game_update()
        nte_game_update_resume()
        nte_game_update_fail()
            
 
            

    if not found:
        print(f"Could not find target word, probably updated")

   
   
   

while True:
    nte_game_update_logic()
    time.sleep(30)
    

