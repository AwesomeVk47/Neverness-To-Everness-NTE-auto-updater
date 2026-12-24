# Neverness-To-Everness-NTE-auto-updater
Script That can Fully auto update NTE unattended



https://github.com/user-attachments/assets/d7683d67-fe97-43c4-9e85-fe31eda7791f



### **What is this?:**
Ever wanted that this game would completely update itself without any manual Intervention? if yes, here is your answer!

### **What does it do?**
This python script looks at the screen and interacts with the launcher using mouse clicks purely for the sole purpose of updating the game without any intervention.

### **PREREQUISITES:**
- **Python** (install this from the official website)  
- **gsudo** (https://github.com/gerardog/gsudo/releases) (get the gsudo.setup.x64.msi under "Assets")  

- **easyocr**  
- **pyautogui**  
- **opencv-python**  
- **numpy**  
(install these ones by running the following in cmd after installing python):  
`pip install easyocr pyautogui opencv-python numpy`


### **Things to do before running the script:**

- Make a **shortcut of your game (IMPORTANT)** such that clicking it opens the launcher with the the game, then rename it to **"NTE launcher"** and paste it where you downloaded the script, overwrite if asked. then enter both the **sub-folders and paste it in there too.** 

- then in your pc settings app go to System > Display, change the resolution to **1920x1080**, **scale to 100%** and orientation to **"Landscape"** (these are temporary and can be reverted once update is over)  

- Launch the shortcut of the game once and **ENSURE** that said game is the one that opens up and **update the launcher of the game itself**.

NOTE: The game must be in **fullscreen or borderless windowed at 1080p resolution** (if you have changed these before and cannot change config now because an update is pending, you can change these via the game config file).  

NOTE2: The game must launch in **keyboard and mouse mode.**  

### **How to download?**  
Under the "Code" button..click the "download as zip" button

### **How to use?**  
just double click "NTE_update_starter.bat"


### **Limitations**  
The pc has to be undisturbed- you cannot use your pc while this script is running, all windows except the launcher / game window should be minimized.


### **FAQ:**
Q: I press update in the launcher and the game updates, why do i need this?  
A: This script updates the game from launcher, opens it, does the in game download, compiling shaders and everything so the next time you boot up the game, its ready to go! plus it can also retry the download in launcher if it fails for some reason.

Q: I want to use my pc, but the script is running!  
A: Just close the script and put the game download in background or close it, your wish!, once you are done with the pc you can fully close the game and launcher (yes that is needed!) and execute the script again, you should not loose any download progress. 
