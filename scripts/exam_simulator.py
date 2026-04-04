import random
import sys
import time

def pantalla_temizle():
    print("\n" * 50)

def main():
    questions = [
        # TEKNİK (15-20 Soru)
        {"soru": "Gerilim(V) 12V, Direnç(R) 4 Ohm ise Akım(I) kaçtır?", "secenekler": ["A) 2A", "B) 3A", "C) 4A", "D) 48A"], "cevap": "B"},
        {"soru": "144 MHz için 1/2 dalga dipol antenin toplam boyu?", "secenekler": ["A) 49cm", "B) 98cm", "C) 196cm", "D) 2m"], "cevap": "B"},
        {"soru": "SWR metre neyi ölçer?", "secenekler": ["A) Ses", "B) Anten Verimliliği", "C) Pil", "D) Isı"], "cevap": "B"},
        {"soru": "Frekans birimi nedir?", "secenekler": ["A) Ohm", "B) Hertz", "C) Volt", "D) Amper"], "cevap": "B"},
        {"soru": "Kondansatörün temel görevi nedir?", "secenekler": ["A) Akımı durdurmak", "B) Elektrik enerjisi depolamak", "C) Isı üretmek", "D) Sesi yükseltmek"], "cevap": "B"},
        {"soru": "Direnç birimi nedir?", "secenekler": ["A) Henry", "B) Ohm", "C) Farad", "D) Weber"], "cevap": "B"},
        {"soru": "FM modülasyonu ne anlama gelir?", "secenekler": ["A) Genlik Modülasyonu", "B) Frekans Modülasyonu", "C) Faz Modülasyonu", "D) Dijital Modülasyon"], "cevap": "B"},
        {"soru": "Yagi anten hangi tip antendir?", "secenekler": ["A) Çok yönlü", "B) Tek yönlü (Directional)", "C) Dikey", "D) Manyetik"], "cevap": "B"},
        
        # İŞLETME (15-20 Soru)
        {"soru": "'QSL' kodu ne anlama gelir?", "secenekler": ["A) Kimsin?", "B) Anlaşıldı/Tamam", "C) Yerim burası", "D) Güle güle"], "cevap": "B"},
        {"soru": "'QRZ' kodu ne anlama gelir?", "secenekler": ["A) Kim çağırıyor?", "B) Frekans değiştir", "C) Bekle", "D) Görüşme bitti"], "cevap": "A"},
        {"soru": "'73' telsizcilikte ne demektir?", "secenekler": ["A) Acil durum", "B) Selamlar/Hürmetler", "C) Saat kaç?", "D) Sinyal çok güçlü"], "cevap": "B"},
        {"soru": "'MAYDAY' ne tür bir çağrıdır?", "secenekler": ["A) Rutin", "B) Acil Durum/İmdat", "C) Deneme", "D) Hava durumu"], "cevap": "B"},
        {"soru": "Fonetik alfabede 'A' harfi nedir?", "secenekler": ["A) Apple", "B) Alpha", "C) Amsterdam", "D) Aero"], "cevap": "B"},
        {"soru": "Fonetik alfabede 'B' harfi nedir?", "secenekler": ["A) Boston", "B) Bravo", "C) Blue", "D) Baker"], "cevap": "B"},
        {"soru": "RST raporunda 'R' (Readability) en yüksek kaçtır?", "secenekler": ["A) 9", "B) 5", "C) 59", "D) 10"], "cevap": "B"},
        {"soru": "VHF çağrı frekansı Türkiye'de hangisidir?", "secenekler": ["A) 144.000", "B) 145.500", "C) 145.000", "D) 433.500"], "cevap": "B"},

        # MEVZUAT (10-15 Soru)
        {"soru": "A Sınıfı belge için baraj puan kaçtır?", "secenekler": ["A) 60", "B) 75", "C) 40", "D) 80"], "cevap": "B"},
        {"soru": "Türkiye ön eki (prefix) nedir?", "secenekler": ["A) TR", "B) TA", "C) TU", "D) TE"], "cevap": "B"},
        {"soru": "Telsizcilikte siyasi konuşma yapmak?", "secenekler": ["A) Serbesttir", "B) Yasaktır", "C) Sadece seçimlerde serbesttir", "D) Ücretlidir"], "cevap": "B"},
        {"soru": "Belge geçerlilik süresi kaç yıldır?", "secenekler": ["A) 5", "B) 10", "C) Süresiz", "D) 20"], "cevap": "B"},
        {"soru": "Amatör telsizcilik sınavlarını hangi kurum yapar?", "secenekler": ["A) BTK", "B) KEGM", "C) TRT", "D) EGM"], "cevap": "B"},
        {"soru": "C Sınıfı belge için baraj puan kaçtır?", "secenekler": ["A) 30", "B) 40", "C) 50", "D) 60"], "cevap": "B"}
    ]

    print("=" * 60)
    print("      📡 AMATÖR TELSİZCİLİK GENİŞLETİLMİŞ SINAV SİMÜLATÖRÜ      ")
    print("=" * 60)
    print(f"Toplam {len(questions)} soru arasından rastgele seçilecek.\n")
    time.sleep(1)

    random.shuffle(questions)
    puan = 0
    test_soru_sayisi = 10 # Her testte 10 soru sorsun

    for i in range(test_soru_sayisi):
        q = questions[i]
        print(f"SORU {i+1}: {q['soru']}")
        for opt in q['secenekler']:
            print(opt)
        
        val = input("\nCevabınız (A/B/C/D): ").strip().upper()
        if val == q['cevap']:
            print("✅ Doğru!")
            puan += (100 / test_soru_sayisi)
        else:
            print(f"❌ Yanlış. Doğru cevap: {q['cevap']}")
        print("-" * 30)

    print(f"\nFinal Puanınız: {round(puan)}")
    if puan >= 75: print("🏆 A SINIFI BELGE ALABİLİRSİNİZ!")
    elif puan >= 60: print("🥈 B SINIFI BELGE ALABİLİRSİNİZ!")
    elif puan >= 40: print("🥉 C SINIFI BELGE ALABİLİRSİNİZ!")
    else: print("❌ BAŞARISIZ. Daha fazla çalışma gerek.")
    print("\nSimülasyon Bitti. 73!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nÇıkış yapıldı. 73!")
        sys.exit()
