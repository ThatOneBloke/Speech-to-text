from tkinter import *
import sounddevice as sd
import numpy as mp
import os
import speech_recognition as sr
from tkinter.filedialog import asksaveasfile
from tkinter import messagebox
import wavio
window = Tk()
window.geometry("600x600")
window.title("Text To speech")
window.config(bg = "red")

def RecordAudio(filename = "audio.wav", duration = 10, sample_rate = 44100):
    print("recording...")
    audio = sd.rec(int(duration * sample_rate), samplerate = sample_rate, channels=1, dtype='int16')
    sd.wait()
    #this makes the recording wait until it is completed
    print("recording is complete!")
    wavio.write(filename, audio, sample_rate, sampwidth = 2)

def translate():
    audioFile = "tempaudio.wav"
    RecordAudio(audioFile)
    recognisor = sr.Recognizer()
    with sr.AudioFile(audioFile) as source:
        print("proccessing the audio...")
        audioData = recognisor.record(source)
        text = recognisor.recognize_google(audioData)
        outputText.delete(1.0, END)
        outputText.insert(END, text)

frame1 = Frame(window, bg = "dark blue", height = "200")
frame2 = Frame(window, bg = "blue", height = "400")
outputText = Text(frame1, height = 4, width = 50)
Heading = Label(frame1, text = "speech to text", bg = "dark blue", fg = "light blue", font = ("Ariel", 30))
EnterLabel = Label(frame2, text = "click here to start recording: ", bg = "dark blue", fg = "light blue", font = ("Ariel", 15))
RecordButton = Button(frame2, text = "record", bg = "dark blue", fg = "light blue", command = translate)

frame1.pack(fill = X)
frame2.pack(fill = X)
Heading.place(x = 180, y = 75)
outputText.place(x = 115, y = 140)
EnterLabel.place(x = 100, y = 200)
RecordButton.place(x = 380, y = 203)


window.mainloop()