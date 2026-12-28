import os
import random
import re
import time
from deep_translator import GoogleTranslator
import scipy.io.wavfile as wav
import sounddevice as sd
import speech_recognition as sr

# === Pengaturan ===
sample_rate = 44100
duration = 4
max_errors = 3
score = 0
errors = 0

words_by_level = {
    "mudah": ["kucing", "anjing", "apel", "susu", "matahari"],
    "sedang": ["pisang", "sekolah", "teman", "jendela", "kuning"],
    "sulit": [
        "teknologi",
        "universitas",
        "informasi",
        "pengucapan",
        "imajinasi",
    ],
}

print("🎮 Selamat datang di game 'Speak Right'!")
print("Pilih tingkat kesulitanmu: mudah / sedang / sulit")
level = input(">>> ").strip().lower()

while level not in words_by_level:
  print("❗ Tingkat kesulitan tidak ditemukan. Coba lagi.")
  level = input(">>> ").strip().lower()

word_list = words_by_level[level].copy()
random.shuffle(word_list)

print(f"\n🟢 Tingkat kesulitan: {level.capitalize()}")
print(
    "🧠 Kamu akan melihat kata dalam Bahasa Indonesia. Ucapkan terjemahan"
    " Bahasa Spanyolnya!"
)
time.sleep(2)

recognizer = sr.Recognizer()
translator = GoogleTranslator(source="id", target="es")


def clean_text(text):
  # Menghapus tanda baca dan artikel sandang bahasa Spanyol (el, la, un, una)
  text = re.sub(r"[^\w\s]", "", text.lower()).strip()
  for prefix in ["el ", "la ", "los ", "las ", "un ", "una "]:
    if text.startswith(prefix):
      text = text[len(prefix) :]
  return text


for word in word_list:
  print(f"\n📣 Kata: {word}")
  print("🎙️ Bicara sekarang...")
  recording = sd.rec(
      int(duration * sample_rate),
      samplerate=sample_rate,
      channels=1,
      dtype="int16",
  )
  sd.wait()
  wav.write("output.wav", sample_rate, recording)
  print("✅ Rekaman selesai, sedang mengenali...")

  try:
    with sr.AudioFile("output.wav") as source:
      audio = recognizer.record(source)
      recognised = recognizer.recognize_google(audio, language="es-ES")
      print("📝 Kamu bilang:", recognised)

      try:
        translation = translator.translate(word)
      except Exception:
        print("⚠️ Ada masalah dengan layanan terjemahan. Kata dilewati.")
        continue

      print("🔤 Terjemahan:", translation)

      if clean_text(recognised) == clean_text(translation):
        score += 1
        print("✅ Benar! +1 poin")
      else:
        errors += 1
        print(
            f"❌ Kurang tepat. Seharusnya: {translation}. Kesalahan:"
            f" {errors}/{max_errors}"
        )
        if errors >= max_errors:
          print("\n💀 Game over. Kamu membuat 3 kesalahan.")
          break

  except sr.UnknownValueError:
    errors += 1
    print(f"😕 Suara tidak terdengar/tidak dikenali. Kesalahan: {errors}/{max_errors}")
    if errors >= max_errors:
      print("\n💀 Game over. Kamu membuat 3 kesalahan.")
      break
  except sr.RequestError as e:
    print(f"❗ Masalah koneksi ke layanan pengenalan suara: {e}")
    break

# Hapus file rekaman sementara
if os.path.exists("output.wav"):
  os.remove("output.wav")

print(f"\n🏁 Permainan selesai! Skormu adalah: {score}/{len(word_list)}")