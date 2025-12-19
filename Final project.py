# M08 - Final Project -  Creating a To Do List
# author: myb
# created: 2025-12-18
# IDE: visual studio code
# voice recorder program
# CODING ASSISTANCE was used in this program

# CodeAssist-Internet: Used code from https://www.geeksforgeeks.org/python/create-a-voice-recorder-using-python/
# import required libraries
import sounddevice as sd
from scipy.io.wavfile import write
import wavio as wv


# Sampling frequency
freq = 44100

# Recording duration
duration = 10

# Start recorder with the given values of duration and sample frequency
recording = sd.rec(int(duration * freq), samplerate=freq, channels=1)

# Record audio for the given number of seconds
sd.wait()

# This will convert the NumPy array to an audio
# file with the given sampling frequency
write("recording0.wav", freq, recording)

# Convert the NumPy array to audio file
wv.write("recording1.wav", recording, freq, sampwidth=1)