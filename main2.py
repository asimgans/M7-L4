import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 15 # detik perekaman
sample_rate = 44100

print("🎙️ Bicaralah sekarang...")
recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
sd.wait()
wav.write("output.wav", sample_rate, recording)
print("✅ Perekaman selesai, sekarang mengenali...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)
try:
    text = recognizer.recognize_google(audio, language="en-EN")
    print("📝 Kamu berkata:", text)

    # Terjemahan teks
    translator = Translator()
    translated = translator.translate(text, dest="id")  # kamu bisa mengganti bahasa tujuan
    print("🌍 Terjemahan ke bahasa Indonesia:", translated.text)

except sr.UnknownValueError:
    print("😕 Suara tidak dapat dikenali.")
except sr.RequestError as e:
    print(f"❗ Error layanan: {e}")