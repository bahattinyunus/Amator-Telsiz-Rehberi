import random
import sys
import time

def ekran_temizle():
    print("\n" * 50)

def baslik_yazdir():
    print("=" * 60)
    print("      📡 AMATÖR TELSİZCİLİK SINAV SİMÜLATÖRÜ v1.1      ")
    print("=" * 60)
    print("   Hazırlayan: Amatör Telsiz Rehberi Topluluğu    ")
    print("=" * 60 + "\n")

def ana_menu():
    questions = [
        {
            "soru": "A Sınıfı amatör telsizcilik belgesi almak için sınavdan en az kaç puan alınmalıdır?",
            "secenekler": ["A) 60", "B) 70", "C) 75", "D) 85"],
            "cevap": "C"
        },
        {
            "soru": "VHF bandında 145.600 MHz çıkış frekansına sahip bir rölenin giriş frekansı kaçtır?",
            "secenekler": ["A) 145.000 MHz", "B) 144.600 MHz", "C) 146.200 MHz", "D) 145.600 MHz"],
            "cevap": "A"
        },
        {
            "soru": "Ohm Kanunu'na göre Gerilim (V), Akım (I) ve Direnç (R) arasındaki ilişki nedir?",
            "secenekler": ["A) V = I / R", "B) V = I * R", "C) I = V * R", "D) R = I * V"],
            "cevap": "B"
        },
        {
            "soru": "Amatör telsizcilikte '73' ifadesi ne anlama gelir?",
            "secenekler": ["A) Sesim geliyor mu?", "B) Görüşme bitti, şarjım bitiyor.", "C) Selamlar ve hürmetler.", "D) Acil durum bildirimi."],
            "cevap": "C"
        },
        {
            "soru": "Bir yarım dalga (1/2) dipol antenin 145 MHz için yaklaşık toplam boyu nedir?",
            "secenekler": ["A) 49 cm", "B) 98 cm", "C) 2 metre", "D) 5 metre"],
            "cevap": "B"
        },
        {
            "soru": "Türkiye'nin uluslararası telsiz ön eki (prefix) nedir?",
            "secenekler": ["A) TU", "B) TR", "C) TA", "D) TZ"],
            "cevap": "C"
        },
        {
            "soru": "SWR (Standing Wave Ratio) metre neyi ölçmek için kullanılır?",
            "secenekler": ["A) Batarya voltajını", "B) Anten verimliliğini ve geri dönen gücü", "C) Ses kalitesini", "D) Frekans sapmasını"],
            "cevap": "B"
        },
        {
            "soru": "Rölelerde kullanılan 'Ton' (CTCSS) sisteminin temel amacı nedir?",
            "secenekler": ["A) Sesi güzelleştirmek", "B) Menzili artırmak", "C) İstenmeyen sinyallerin röleyi açmasını önlemek", "D) Cihazı soğutmak"],
            "cevap": "C"
        }
    ]

    baslik_yazdir()
    print("Sınav simülasyonu başlatılıyor... Toplam 8 soru sorulacaktır.")
    print("Başarılar dileriz! 73!\n")
    time.sleep(1.5)

    puan = 0
    random.shuffle(questions)

    for i, q in enumerate(questions):
        print(f"SORU {i+1}: {q['soru']}")
        for opt in q['secenekler']:
            print(opt)
        
        while True:
            cevap = input("\nCevabınız (A/B/C/D): ").strip().upper()
            if cevap in ['A', 'B', 'C', 'D']:
                break
            print("Lütfen sadece A, B, C veya D giriniz!")
        
        if cevap == q['cevap']:
            print("✅ TEBRİKLER! DOĞRU CEVAP.")
            puan += (100 / len(questions))
        else:
            print(f"❌ MAALESEF YANLIŞ! Doğru cevap: {q['cevap']}")
        print("-" * 30 + "\n")
        time.sleep(0.5)

    final_skor = round(puan)
    print(f"--- SINAV SONUCU ---")
    print(f"Toplam Puanınız: {final_skor}")
    
    if final_skor >= 75:
        print("🏆 TEBRİKLER! A SINIFI belge almaya hak kazandınız!")
    elif final_skor >= 60:
        print("🥈 BAŞARILI! B SINIFI belge almaya hak kazandınız!")
    elif final_skor >= 40:
        print("🥉 GEÇER! C SINIFI belge almaya hak kazandınız!")
    else:
        print("❌ ÜZGÜNÜZ! Sınavdan kaldınız. KEGM soru havuzuna daha çok çalışmalısınız.")

    print("\nSimülasyon sona erdi. 73!")

if __name__ == "__main__":
    try:
        main_sorular = ana_menu()
    except KeyboardInterrupt:
        print("\n\nSınav yarıda kesildi. 73!")
        sys.exit()
