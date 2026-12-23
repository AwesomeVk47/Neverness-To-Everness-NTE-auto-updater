import easyocr
import pyautogui
import cv2
import numpy as np
import time
import sys
import re

# Outside everything - load ONCE
reader = easyocr.Reader(['en'])

REGION = (885, 129, 963, 775)

def nte_game_update():
    target_word = "Play"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot(region=REGION)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2) + REGION[0]
            center_y = int((bbox[0][1] + bbox[2][1]) / 2) + REGION[1]
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")
           


def nte_game_update_resume():
    target_word = "Confirm"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot(region=REGION)
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
            
            center_x = int((bbox[0][0] + bbox[2][0]) / 2) + REGION[0]
            center_y = int((bbox[0][1] + bbox[2][1]) / 2) + REGION[1]
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")





def nte_game_update_fail():
    target_word = "Retry"
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])#

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        # Clean the text and check if our target word is in it
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
            center_x = int((bbox[0][0] + bbox[2][0]) / 2)
            center_y = int((bbox[0][1] + bbox[2][1]) / 2)
            pyautogui.moveTo(center_x, center_y, duration=0.5)
            time.sleep(2)
            pyautogui.click() #actually click
            
            time.sleep(2)
            pyautogui.moveTo(1016, 563, duration=0.5)
            
            found = True
            break

    if not found:
        print(f"Could not find target word, probably updated")

# Run the function
#nte_game_update()
#nte_game_update_resume()
##nte_game_update_fail()

def nte_game_update_logic():
    target_word = "login"
    pattern = re.escape(target_word).replace(r'\ ', r'\s+')
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        #print(f"OCR read: {text!r} (confidence: {prob:.2f})")  # <-- add this to print OCR result
        # Clean the text and check if our target word is in it
        #if target_word.lower() in text.lower():
        #if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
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
#        nte_game_update()
#        nte_game_update_resume()
#        nte_game_update_fail()
            
            #found = True
            

    if not found:
        print(f"Could not find target word, probably updated")
        
   
   
    target_word = "Start"
    #pattern = re.escape(target_word).replace(r'\ ', r'\s+')
    # 1. Initialize the Reader (English)
    # Note: This may take a moment to download the model on the first run
    #reader = easyocr.Reader(['en'])

    print(f"Scanning screen for: target word...")

    # 2. Take a screenshot and convert it for OpenCV
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    # 3. Read the text from the image
    # results returns: [ ([box_coords], "text", confidence), ... ]
    results = reader.readtext(frame)

    found = False
    for (bbox, text, prob) in results:
        #print(f"OCR read: {text!r} (confidence: {prob:.2f})")  # <-- add this to print OCR result
        # Clean the text and check if our target word is in it
        #if target_word.lower() in text.lower():
        #if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
        if re.search(rf'\b{target_word}\b', text, re.IGNORECASE):  # <-- fix here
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
            
            #found = True
            

    if not found:
        print(f"Could not find target word, probably updated")

   
   
   

while True:
    nte_game_update_logic()
    time.sleep(30)
    

