from scipy.io.wavfile import write
import sounddevice as sd

fs: int = 16000
seconds: int = 5

print("Habla...")
audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
sd.wait()
write("audio.wav", fs, audio)

print("Guardado como audio.wav")
