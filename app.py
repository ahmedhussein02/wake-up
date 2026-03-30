import os
import time, webbrowser, numpy as np, pyaudio
from scipy import signal
import subprocess

link = ""
terminalCommand = ""
programPath = r""

# MUST ADJUST THESE 4 VALUES
minPowerThreshold, maxPowerThreshold = 0.6, 10 # previous values: 1, 3.5
amplitudeThreshold = 0.0005 # increase this value if device's mic is sensitive
intervalBetweenClaps = 2  # if exceeded then clapCount=0

samplingRate, frameDuration = 44100, 0.02
frameSize = int(samplingRate * frameDuration)
debounceTime = 0.3   # prevents registering one clap as multiple claps

p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paFloat32, channels=1, rate=samplingRate, input=True, frames_per_buffer=frameSize)
sos = signal.butter(2, [1400, 1800], btype="bandpass", fs=samplingRate, output="sos")
state = np.zeros((sos.shape[0], 2))
window = signal.windows.hann(frameSize)

clapCount, firstClapTime, lastPeakTime = 0, None, 0

while True:

    frame = np.frombuffer(stream.read(frameSize, exception_on_overflow=False), dtype=np.float32) * window
    filteredFrame, state = signal.sosfilt(sos, frame, zi=state)
    fft = np.fft.rfft(frame)
    frequencies = np.fft.rfftfreq(len(frame), 1/samplingRate)
    magnitudes = np.abs(fft)
    bandMask = (frequencies >= 1400) & (frequencies <= 1800)
    bandPower = np.sum(magnitudes[bandMask])    
    peaks, _ = signal.find_peaks(np.abs(filteredFrame), height=amplitudeThreshold)
    currentTime = time.time()

    # print("Band power:", bandPower)

    if peaks.size > 0 and currentTime - lastPeakTime > debounceTime and minPowerThreshold < bandPower < maxPowerThreshold:
        lastPeakTime = currentTime

        if clapCount == 0:
            clapCount, firstClapTime = 1, currentTime
            # print("First clap")

        elif currentTime - firstClapTime <= intervalBetweenClaps:
            webbrowser.open(link)
            os.system(terminalCommand)
            subprocess.Popen(programPath)

            # print("Second clap → Action(s) triggered")
            # clapCount, firstClapTime = 0, None

            stream.stop_stream()
            stream.close()
            p.terminate()
            exit()


    if clapCount == 1 and currentTime - firstClapTime > intervalBetweenClaps:
        # print("Timeout → reset")
        clapCount, firstClapTime = 0, None