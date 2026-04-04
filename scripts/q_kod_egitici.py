import random
import sys
import time

def ekran_temizle():
    print("\n" * 50)

def q_kod_egitimi():
    q_kodlari = {
        "QSL": "Anlaşıldı / Kartımı gönderdim.",
        "QSO": "Haberleşme / Görüşme.",
        "QRZ": "Kim çağırıyor?",
        "QTH": "Bulunduğum yer (Konum).",
        "QSY": "Frekans değiştirme.",
        "QRX": "Beklemede kalın.",
        "QRM": "Başka bir istasyonun girişimi (Parazit).",
        "QRN": "Atmosferik gürültü (Statik).",
        "QRG": "Frekans değerini doğrulamak.",
        "QRV": "Haberleşmeye hazır olmak."
    }

    print("\n--- Q KODU EĞİTİMİ ---")
    print("Q kodunun anlamını tahmin edin.\n")
    
    kodlar = list(q_kodlari.keys())
    random.shuffle(kodlar)

    skor = 0
    for kod in kodlar[:5]:
        print(f"Q Kodu: {kod}")
        cevap = input("Anlamı nedir?: ").strip().lower()
        if any(kelime in cevap for kelime in q_kodlari[kod].lower().split()):
            print("✅ Harika! Doğru tahmin.")
            skor += 1
        else:
            print(f"❌ Yaklaşamadınız. Doğru cevap: {q_kodlari[kod]}")
        print("-" * 20)

    print(f"\nQ Kodu Skorunuz: {skor}/5")

def alfabe_egitimi():
    alfabe = {
        "A": "Alpha", "B": "Bravo", "C": "Charlie", "D": "Delta",
        "E": "Echo", "F": "Foxtrot", "G": "Golf", "H": "Hotel",
        "I": "India", "J": "Juliett", "K": "Kilo", "L": "Lima",
        "M": "Mike", "N": "November", "O": "Oscar", "P": "Papa",
        "Q": "Quebec", "R": "Romeo", "S": "Sierra", "T": "Tango",
        "U": "Uniform", "V": "Victor", "W": "Whiskey", "X": "X-ray",
        "Y": "Yankee", "Z": "Zulu"
    }

    print("\n--- FONETİK ALFABE EĞİTİMİ ---")
    print("Harfin fonetik karşılığını yazın.\n")

    harfler = list(alfabe.keys())
    random.shuffle(harfler)

    skor = 0
    for harf in harfler[:5]:
        cevap = input(f"Harf: {harf} -> ").strip().capitalize()
        if cevap == alfabe[harf]:
            print("✅ DOĞRU!")
            skor += 1
        else:
            print(f"❌ YANLIŞ! Doğru cevap: {alfabe[harf]}")
        print("-" * 20)

    print(f"\nAlfabe Skorunuz: {skor}/5")

def main():
    while True:
        ekran_temizle()
        print("=" * 50)
        print("     📡 AMATÖR TELSİZ EĞİTİM ARACI v1.2     ")
        print("=" * 50)
        print("1. Q Kodları Eğitimi")
        print("2. Fonetik Alfabe Eğitimi")
        print("3. Çıkış")
        print("-" * 50)
        
        secim = input("Seçiminizi yapın (1-3): ").strip()
        
        if secim == "1":
            q_kod_egitimi()
            input("\nDevam etmek için ENTER'a basın...")
        elif secim == "2":
            alfabe_egitimi()
            input("\nDevam etmek için ENTER'a basın...")
        elif secim == "3":
            print("\n73! Başarılar dileriz.")
            break
        else:
            print("\nGeçersiz seçim!")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nÇıkış yapıldı. 73!")
        sys.exit()
