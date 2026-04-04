# 📊 SWR (Duran Dalga Oranı) ve Kablo Kayıpları

Telsiz istasyonunuzun verimliliği, telsizden çıkan enerjinin ne kadarının antene ulaştığına ve ne kadarının kabloda harcandığına bağlıdır.

---

## 📉 1. SWR ve Yansıyan Güç Tablosu

SWR (Standing Wave Ratio) 1:1 olduğunda tüm güç antene iletilir. SWR yükseldikçe, enerji telsize geri döner ve ısıya dönüşür.

| SWR Oranı | Yansıyan Güç (%) | Kayıp (dB) | Durum |
| :---: | :---: | :---: | :--- |
| **1.0 : 1** | %0.0 | 0.00 | **İdeal** |
| **1.5 : 1** | %4.0 | 0.18 | **Çok İyi** |
| **2.0 : 1** | %11.1 | 0.51 | **Kabul Edilebilir** |
| **2.5 : 1** | %18.4 | 0.88 | **Sınırda (Tuner Gerekli)** |
| **3.0 : 1** | %25.0 | 1.25 | **Kötü (Cihaz Isınır)** |
| **5.0 : 1** | %44.4 | 2.55 | **Tehlikeli (Çıkış Katı Yanabilir)** |

---

## 🔌 2. Koaksiyel Kablo Karşılaştırması

Frekans yükseldikçe (HF -> VHF -> UHF), kablo içindeki kayıp (attenuation) logaritmik olarak artar. Kablo seçimi bu yüzden kritiktir.

### 100 Metre Başına Kayıp (dB) - Yaklaşık Değerler

| Kablo Tipi | 30 MHz (HF) | 145 MHz (VHF) | 435 MHz (UHF) | Önerilen Kullanım |
| :--- | :---: | :---: | :---: | :--- |
| **RG-58** | 8.2 dB | 18.5 dB | 32.5 dB | Kısa mesafe HF, araçlar. |
| **RG-213** | 3.8 dB | 8.5 dB | 15.5 dB | Standart sabit istasyonlar. |
| **LMR-400** | 2.2 dB | 5.0 dB | 8.9 dB | **UHF ve uzun hatlar için ideal.** |
| **RG-8X** | 6.5 dB | 15.2 dB | 27.5 dB | "Mini-8", orta halli HF. |

---

## 💡 Verimlilik İçin Altın Kurallar

1.  **En Kısa Kablo:** Kablo ne kadar uzunsa kayıp o kadar fazladır. İhtiyacınızdan fazla kablo kullanmayın.
2.  **Konnektör Kalitesi:** Ucuz PL-259 veya N-tipi konnektörler, yüksek frekanslarda SWR'yi bozabilir ve su sızdırabilir.
3.  **Hava Şartları:** Kablonun dış kılıfındaki küçük bir çatlak, içine su girmesine ve kaybın %500 artmasına neden olur. Dış bağlantıları mutlaka kendinden eriyen bant (self-amalgamating tape) ile izole edin.

**73! Verimli ve temiz sinyaller dileriz.**
