import random
import sys

def clear_screen():
    print("\n" * 50)

def main():
    questions = [
        {
            "question": "A Sınıfı amatör telsizcilik belgesi almak için sınavdan en az kaç puan alınmalıdır?",
            "options": ["A) 60", "B) 70", "C) 75", "D) 85"],
            "answer": "C"
        },
        {
            "question": "VHF bandında 145.600 MHz çıkış frekansına sahip bir rölenin giriş frekansı kaçtır?",
            "options": ["A) 145.000 MHz", "B) 144.600 MHz", "C) 146.200 MHz", "D) 145.600 MHz"],
            "answer": "A"
        },
        {
            "question": "Ohm Kanunu'na göre Gerilim (V), Akım (I) ve Direnç (R) arasındaki ilişki nedir?",
            "options": ["A) V = I / R", "B) V = I * R", "C) I = V * R", "D) R = I * V"],
            "answer": "B"
        },
        {
            "question": "Amatör telsizcilikte '73' ifadesi ne anlama gelir?",
            "options": ["A) Sesim geliyor mu?", "B) Görüşme bitti, şarjım bitiyor.", "C) Selamlar ve hürmetler.", "D) Acil durum bildirimi."],
            "answer": "C"
        },
        {
            "question": "Bir yarım dalga (1/2) dipol antenin 145 MHz için yaklaşık boyu nedir?",
            "options": ["A) 49 cm", "B) 98 cm", "C) 2 metre", "D) 5 metre"],
            "answer": "B"
        }
    ]

    print("=" * 40)
    print("  AMATÖR TELSİZ SINAV SİMÜLATÖRÜ v1.0  ")
    print("=" * 40)
    print("Sınav başlıyor... Başarılar! 73!\n")

    score = 0
    random.shuffle(questions)

    for i, q in enumerate(questions):
        print(f"Soru {i+1}: {q['question']}")
        for opt in q['options']:
            print(opt)
        
        choice = input("\nCevabınız (A/B/C/D): ").strip().upper()
        
        if choice == q['answer']:
            print("✅ DOĞRU!")
            score += 20
        else:
            print(f"❌ YANLIŞ! Doğru cevap: {q['answer']}")
        print("-" * 20)

    print(f"\nTOPLAM PUAN: {score}")
    
    if score >= 75:
        print("🏆 A Sınıfı Belge Almaya Hak Kazandınız!")
    elif score >= 60:
        print("🥈 B Sınıfı Belge Almaya Hak Kazandınız!")
    elif score >= 40:
        print("🥉 C Sınıfı Belge Almaya Hak Kazandınız!")
    else:
        print("❌ Üzgünüz, sınavdan kaldınız. Daha çok çalışmalısınız.")

    print("\nSimülasyon bitti. 73!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nÇıkış yapıldı. 73!")
        sys.exit()
