import sys

def lonlat_to_maidenhead(lon, lat):
    """
    Latitude/Longitude koordinatlarını Maidenhead Grid Square locator koduna dönüştürür.
    """
    # Enlem ve boylam sınırlandırması
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        return "Hata: Geçersiz koordinatlar."

    # Boylam düzeltmesi (0-360) ve Enlem düzeltmesi (0-180)
    lon += 180
    lat += 90

    # 1. Alan (Field) - Harf (A-R)
    field_lon = chr(int(lon / 20) + ord('A'))
    field_lat = chr(int(lat / 10) + ord('A'))

    # 2. Kare (Square) - Rakam (0-9)
    square_lon = str(int((lon % 20) / 2))
    square_lat = str(int((lat % 10) / 1))

    # 3. Alt Kare (Sub-square) - Harf (a-x)
    sub_lon = chr(int((lon % 2) * 12) + ord('a'))
    sub_lat = chr(int((lat % 1) * 24) + ord('a'))

    return f"{field_lon}{field_lat}{square_lon}{square_lat}{sub_lon}{sub_lat}"

def main():
    print("=" * 50)
    print("      🗺️ MAIDENHEAD GRID LOCATOR HESAPLAYICI      ")
    print("=" * 50)
    print("Enlem ve boylam bilgilerinizi girerek Grid Locator kodunuzu bulun.\n")
    
    try:
        lat = float(input("Enlem (Latitude) - Örn: 39.9334: "))
        lon = float(input("Boylam (Longitude) - Örn: 32.8597: "))
        
        grid = lonlat_to_maidenhead(lon, lat)
        print(f"\n📍 Sizin Koordinatlarınız: {lat}, {lon}")
        print(f"📡 Maidenhead Grid Locator: {grid}")
        print(f"🔍 Örnek (Ankara): KN41ob")
        
    except ValueError:
        print("\n❌ Hata: Lütfen geçerli sayısal koordinatlar girin.")
    except Exception as e:
        print(f"\n❌ Beklenmeyen bir hata oluştu: {e}")

    print("\n73! İyi görüşmeler.")

if __name__ == "__main__":
    main()
