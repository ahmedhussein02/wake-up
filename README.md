# `Two Claps to Wake Up`

#### Wake up your device!
##### Just Two claps will get you started.

#### Open your everyday work apps and environment with just two claps!
#### By Clapping twice you will:
- Open your websites like ChatGPT, Gemini, Youtube, Netflix, Coursera, etc..
- Open your .exe apps like Spotify, VS Code, Postman, Wallpaper Engine, etc..

## Instructions
### 1. Install Dependencies
```bash
pip install -r requirements.txt
```
### 2. Edit app.py
- Specify the Links, Apps you want to open
- Uncomment all comments inside the loop
- Comment "exit()" and the 3 lines above it
- Modify minPowerThreshold and maxPowerThreshold and amplitudeThreshold depending on your device's mic sensitivity
- If you prefer quiter sounds like 'finger snapping' use low values, example: minPowerThreshold, maxPowerThreshold = 0.07, 0.50
- Run the program to experiment and decide on suitable values for minPowerThreshold & maxPowerThreshold
- Once done with experimenting, comment all uncommented statements inside the loop, uncomment "exit()" and the 3 lines above it
### 3. Prepare Script
```bash
@echo off
cd /d Path
start "" pythonw app.py
exit
```
> Copy & Paste inside "run.txt"
> Replace "Path" with "app.py" directory
> Save as .bat
> Right click the .bat file -> Click "Create shortcut" -> Right click the shortcut -> Click "Properties" -> Find and click "Shortcut key" -> Assign your own shortcut -> apply & ok .
> Move shortcut to "C:\ProgramData\Microsoft\Windows\Start Menu"
> Done. Test it by using your shortcut then clapping.