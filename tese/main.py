# from vosk import Model, KaldiRecognizer
# import wave
# import json

# model = Model("vosk-model-small-es-0.42")
# rec = KaldiRecognizer(model, 16000)

# wf = wave.open("audio.wav", "rb")

# while True:
#     data = wf.readframes(4000)
#     if len(data) == 0:
#         break
#     if rec.AcceptWaveform(data):
#         print(rec.Result())
#     else:
#         print(rec.PartialResult())

# print(rec.FinalResult())

import openai

from openai import OpenAI

client = OpenAI()

with open("audio.wav", "rb") as audio:
    result = client.audio.transcriptions.create(
        model="whisper-1",
        file=audio,
        language="es"
    )

print(result.text)

