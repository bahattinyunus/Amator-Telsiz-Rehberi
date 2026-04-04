import random
import time
import sys

def rst_rapor_uretici():
    r_values = {
        1: "Anlaşılamaz / Okunamaz (Unreadable)",
        2: "Zorlukla okunabiliyor, kelimeler seçilemiyor.",
        3: "Güçlükle okunuyor (Readable with considerable difficulty).",
        4: "Okunabiliyor (Readable with practically no difficulty).",
        5: "Mükemmel okunuyor (Perfectly readable)."
    }
    
    s_values = {
        1: "Çok zayıf, duyulmuyor.",
        2: "Zayıf sinyal.",
        3: "Zayıf ama anlaşılır.",
        5: "Orta seviye sinyal.",
        7: "Güçlü sinyal.",
        9: "Çok güçlü sinyal!"
    }

    print("=" * 50)
    print("      📊 RST SİNYAL RAPORU EĞİTİCİSİ v1.0      ")
    print("=" * 50)
    print("Senaryolara göre uygun RST raporunu verin.\n")

    puan = 0
    for i in range(3):
        r = random.choice(list(r_values.keys()))
        s = random.choice(list(s_values.keys()))
        
        print(f"SENARYO {i+1}:")
        print(f"Durum: Karşı istasyonun sesi '{r_values[r]}'")
        print(f"S-Metre: Telsizinizdeki sinyal göstergesi '{s_values[s]}' seviyesinde.")
        
        cevap = input("\nTahmini RST Raporu (Örn: 59): ").strip()
        beklenen = f"{r}{s}"
        
        if cevap == beklenen:
            print(f"✅ Harika! {cevap} tam isabet.")
            puan += 1
        else:
            print(f"❌ Yanlış. Beklenen rapor: {beklenen}")
        print("-" * 20)

    print(f"\nEğitim Bitti. Skorunuz: {puan}/3")
    print("Unutmayın: 5-9 (59) amatör telsizcilikte 'Her şey yolunda' demektir.")

if __name__ == "__main__":
    try:
        rst_rapor_uretici()
    except KeyboardInterrupt:
        print("\nÇıkış yapıldı. 73!")
        sys.exit()
