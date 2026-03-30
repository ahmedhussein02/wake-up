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
    1.	Specify the links and apps you want to open
	2.	Uncomment all comments inside the loop
	3.	Comment exit() and the 3 lines above it
	4.	Modify minPowerThreshold, maxPowerThreshold, and amplitudeThreshold depending on your device’s mic sensitivity
	5.	If you prefer quieter sounds like finger snapping, use low values. Example: minPowerThreshold, maxPowerThreshold = 0.07, 0.50
	6.	Run the program to experiment and decide on suitable values for minPowerThreshold and maxPowerThreshold
	7.	Once done with experimenting, comment all uncommented statements inside the loop
	8.	Uncomment exit() and the 3 lines above it
### 3. Prepare Script
```bash
@echo off
cd /d Path
start "" pythonw app.py
exit
```
    1.	Copy and paste the script inside run.txt
	2.	Replace Path with the directory of app.py
	3.	Save the file as .bat
	4.	Right-click the .bat file and click Create shortcut
	5.	Right-click the shortcut and open Properties
	6.	Find and click Shortcut key
	7.	Assign your preferred shortcut key, then click Apply and OK
	8.	Move the shortcut to: C:\ProgramData\Microsoft\Windows\Start Menu
	9.	Done. Test it by using your shortcut and clapping