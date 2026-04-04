import random
import sys
import time

def pantalla_temizle():
    print("\n" * 50)

def mors_ritim_cal(char, morse):
    print(f"Harf: {char}  Ritim: {morse}", end="\r")
    for symbol in morse:
        if symbol == ".":
            # DIT sesi simülasyonu
            print("🔊 " + morse, end="\r")
            time.sleep(0.2)
        elif symbol == "-":
            # DAH sesi simülasyonu
            print("🔊🔊 " + morse, end="\r")
            time.sleep(0.4)
        time.sleep(0.1) # Sembol arası boşluk
    print(" " * 30, end="\r")

def mors_egitimi():
    mors_alfabesi = {
        "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
        "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
        "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
        "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
        "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--.."
    }

    print("\n--- MORS RİTİM EĞİTİMİ (DIT/DAH) ---")
    print("Harfin ritmini (nokta/çizgi) tahmin edin.\n")
    
    harfler = list(mors_alfabesi.keys())
    random.shuffle(harfler)

    skor = 0
    test_sayisi = 5
    
    for i in range(test_sayisi):
        harf = harfler[i]
        print(f"Soru {i+1}: '{harf}' harfinin Mors ritmi nedir?")
        
        cevap = input("Cevap (Örn: .-): ").strip()
        
        if cevap == mors_alfabesi[harf]:
            print("✅ TEBRİKLER! Doğru ritim.")
            skor += 1
        else:
            print(f"❌ YANLIŞ! '{harf}' harfi: {mors_alfabesi[harf]}")
        
        # Ritmi görsel olarak oynat
        print("Ritmi dinleyin (Görsel Simülasyon):")
        mors_ritim_cal(harf, mors_alfabesi[harf])
        print("\n" + "-" * 20)

    print(f"\nEğitim Bitti. Skorunuz: {skor}/{test_sayisi}")

def main():
    pantalla_temizle()
    print("=" * 50)
    print("      📻 MORS RİTİM AKADEMİSİ v1.0      ")
    print("=" * 50)
    print("Mors alfabesini ritimlerle öğrenmeye başlayın.")
    print("Unutmayın: Mors bir yazı değil, bir dildir.")
    
    try:
        mors_egitimi()
    except KeyboardInterrupt:
        print("\n\n73! Başarılar.")
        sys.exit()

    print("\n73! İyi çalışmalar.")

if __name__ == "__main__":
    main()
