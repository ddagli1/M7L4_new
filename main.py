import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

# === Ayarlamalar ===
sample_rate = 44100
duration = 4  # kayıt saniyeleri
max_errors = 3
skor = 0
errors = 0

# === Seviyelere göre kelimeler ===
seviyelere_göre_kelimeler = {
    "kolay": ["cat", "dog", "apple", "milk", "sun"],
    "orta": ["banana", "school", "friend", "window", "yellow"],
    "zor": ["technology", "university", "information", "pronunciation", "imagination"]
}

# === Zorluk seçimi ===
print("🎮 'Doğru Konuş' oyununa hoş geldiniz!")
print("Zorluk seviyesini seçin: kolay / orta / zor")
level = input(">>> ").strip().lower()

while level not in seviyelere_göre_kelimeler :
    print("❗ Seviye bulunamadı. Tekrar deneyin.")
    level = input(">>> ").strip().lower()

kelime_list = seviyelere_göre_kelimeler[level]
random.shuffle(kelime_list)

print(f"\n🟢 Zorluk seviyesi: {level.capitalize()}")
print("🧠 Türkçe bir kelime göreceksiniz. İngilizce çevirisini telaffuz etmeye çalışın.")
time.sleep(2)

# === Araçların başlatılması ===
recognizer = sr.Recognizer()
translator = Translator()

# === Ana oyun döngüsü ===
for kelime in kelime_list:
    print(f"\n📣 Kelime: {kelime}")

    # 🎙 Konuşma kaydı
    print("🎙 Şimdi konuşun...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("✅ Kayıt tamamlandı, tanımlanıyor...")

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        tanımlanan = recognizer.recognize_google(audio, language="en").lower()
        print("📝 Şunu söylediniz:", tanımlanan )

        ceviri = translator.translate(word, src="tr", dest="en").text.lower()
        print("🔤 Çeviri:", ceviri )

        # Cevabı karşılaştırma
        if tanımlanan == ceviri :
            skor += 1
            print("✅ Doğru! +1 puan")
        else:
            errors += 1
            print(f"❌ Tam olarak değil. Beklenen: {ceviri}. Hatalar: {errors}/{max_errors}")

        if errors >= max_errors:
            print("\n💀 Oyun bitti. 3 hata yaptın.")
            break

    except sr.UnknownValueError:
        errors += 1
        print(f"😕 Konuşma tanınamadı. Hatalar: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\n💀 Oyun bitti. 3 hata yaptın.")
            break

    except sr.RequestError as e:
        print(f"❗ Hizmet hatası: {e}")
        break

# === Sonuçlar ===
print(f"\n🏁 Tebrikler! Puanınız: {skor}")
