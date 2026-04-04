import math
import sys

def toroid_hesapla(AL, L_target):
    """
    Hedef mikrohenry (uH) değerine ulaşmak için gereken sarım sayısını (N) hesaplar.
    Formül: N = 100 * sqrt(L / AL)
    """
    if AL <= 0 or L_target <= 0:
        return None
    
    N = 100 * math.sqrt(L_target / AL)
    return round(N)

def main():
    # Yaygın Toroidlerin AL Değerleri (yaklaşık)
    AL_TABLOSU = {
        "T37-2 (Kırmızı)": 4.0,
        "T50-2 (Kırmızı)": 4.9,
        "T68-2 (Kırmızı)": 5.7,
        "T37-6 (Sarı)": 3.0,
        "T50-6 (Sarı)": 4.0,
        "T68-6 (Sarı)": 4.7,
        "FT37-43 (Ferrit)": 350.0,
        "FT50-43 (Ferrit)": 523.0,
        "FT140-43 (Ferrit)": 885.0
    }

    print("=" * 60)
    print("      🌀 TOROİD SARIM HESAPLAYICI (MÜHENDİSLİK) v1.0      ")
    print("=" * 60)
    print("İstediğiniz indüktans (uH) için kaç sarım yapmalısınız?\n")

    print("Örnek AL Değerleri Listesi:")
    for i, (isim, deger) in enumerate(AL_TABLOSU.items(), 1):
        print(f"{i}. {isim}: {deger}")
    print("------------------------------------------------------------")

    try:
        secim = input("Tablodan bir toroid seçin (1-9) veya manuel AL değeri girin: ")
        
        if secim.isdigit() and 1 <= int(secim) <= len(AL_TABLOSU):
            secili_isim = list(AL_TABLOSU.keys())[int(secim)-1]
            AL = AL_TABLOSU[secili_isim]
            print(f"> Seçilen: {secili_isim} (AL={AL})")
        else:
            AL = float(secim)
            print(f"> Manuel AL değeri: {AL}")

        L_target = float(input("Hedef İndüktans (uH) - Örn: 10.5: "))
        
        N = toroid_hesapla(AL, L_target)
        
        if N:
            print("\n" + "*" * 50)
            print(f"✅ GEREKEN SARIM SAYISI: {N} SARIM")
            print("*" * 50)
            print("İpucu: Her çekirdek geçişi bir sarım demektir.")
            print("Sargıları çekirdeğe dengeli dağıtmaya özen gösterin.")
        else:
            print("\n❌ Hata: Sıfırdan büyük değerler girmelisiniz.")

    except ValueError:
        print("\n❌ Hata: Lütfen geçerli bir sayı girin.")
    except Exception as e:
        print(f"\n❌ Beklenmeyen bir hata oluştu: {e}")

    print("\n73! Verimli devreler dileriz.")

if __name__ == "__main__":
    main()
