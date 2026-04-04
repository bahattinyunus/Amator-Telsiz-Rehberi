![Amateur Radio Guide Header](assets/header.png)

<div align="center">

# 📡 Amatör Telsiz Rehberi (A-Z Amatör Telsizcilik)
**Türkiye'nin En Kapsamlı, Profesyonel ve Açık Kaynaklı Amatör Telsiz Ansiklopedisi**

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-yellow.svg)](LICENSE)
[![Katkı Bekleniyor](https://img.shields.io/badge/PR'lar-Bekleniyor-blue.svg)](.github/CONTRIBUTING.md)
[![Radyo Standartları](https://img.shields.io/badge/Radyo-IARU_Region_1-orange.svg)](docs/frekanslar/band-plani.md)
[![Durum](https://img.shields.io/badge/Durum-Aktif_Geli%C5%F1me-green.svg)](https://github.com/arch-yunus/Amator-Telsiz-Rehberi)

[📘 Nedir?](#1-amatör-telsizcilik-nedir) • [🚀 Hazırlık](#2-lisans-süreci-ve-sınav-hazırlığı-kegm) • [📻 Teknik](#3-temel-rf-ve-elektronik-kavramları) • [🤝 Katkı](#7-katkıda-bulunma)

</div>

---

 Bu depo, amatör telsizcilik dünyasına yeni adım atacak meraklılar için uçtan uca bir yol haritası sunmak amacıyla oluşturulmuştur. Lisans alma sürecinden sistem mimarisine, anten tasarımından dijital haberleşme modlarına kadar tüm temel bilgileri burada bulabilirsiniz.

---

## 📑 İçindekiler
* [1. Amatör Telsizcilik Nedir?](#1-amatör-telsizcilik-nedir)
* [2. Lisans Süreci ve Sınav Hazırlığı (KEGM)](#2-lisans-süreci-ve-sınav-hazırlığı-kegm)
* [3. Temel RF ve Elektronik Kavramları](#3-temel-rf-ve-elektronik-kavramları)
* [4. Donanım ve Sistem Seçimi](#4-donanım-ve-sistem-seçimi)
* [5. Operatörlük Etiği ve Q Kodları](#5-operatörlük-etiği-ve-q-kodları)
* [6. Dijital Modlar ve Yazılım Tabanlı Radyo (SDR)](#6-dijital-modlar-ve-yazılım-tabanlı-radyo-sdr)
* [7. İşletme Rehberleri: QSO ve Sayısal Dünyalar](#7-işletme-rehberleri-qso-ve-sayısal-dünyalar)
* [8. İleri Seviye: Afet ve Uydu Haberleşmesi](#8-ileri-seviye-afet-ve-uydu-haberleşmesi)
* [9. Katkıda Bulunma](#9-katkıda-bulunma)

---

## 1. Amatör Telsizcilik Nedir?
Amatör telsizcilik (HAM Radio), sadece cihaz üzerinden konuşmak değildir; elektromanyetik spektrumu anlamak, kendi haberleşme sistemini (anten, devre, yazılım) kurmak ve acil durumlarda (deprem vb.) kesintisiz iletişim sağlamaktır. 

*   **Teknik Disiplin:** Haberleşme teorisini ve elektroniği deneme-yanılma yoluyla öğrenmektir.
*   **Sivil Görev:** Felaket anlarında telefon ve internet şebekeleri çöktüğünde toplumsal iletişimin can damarıdır.
*   **Küresel Sosyalleşme:** Sinyallerinizle dünyanın öbür ucundaki bir amatörle (DX) teknik bilgi alışverişinde bulunmaktır.

---

## 2. Lisans Süreci ve Sınav Hazırlığı (KEGM)
Türkiye'de yasal olarak telsiz mandalına basabilmek için **Kıyı Emniyeti Genel Müdürlüğü (KEGM)** tarafından düzenlenen sınavda başarılı olmanız zorunludur.

### Sınav Kategorileri (A/B/C)
| Sınıf | Puan | Yetki Seviyesi |
| :--- | :--- | :--- |
| **A Sınıfı** | 75-100 | En geniş bant ve yüksek güç (kW seviyeleri) yetkisi. |
| **B Sınıfı** | 60-74 | HF ve VHF/UHF bantlarında orta güç yetkisi. |
| **C Sınıfı** | 40-59 | Başlangıç seviyesi: VHF/UHF kısıtlı güç (Genellikle SWL - Dinleyici odaklı). |

*   **Sınav Başvurusu:** e-Devlet üzerinden KEGM modülü ile yapılır.
*   **Müfredat:** İşletme, Teknik ve Mevzuat olmak üzere 3 ana başlıktan oluşur.
*   **Çalışma:** Repo içindeki [Sınav Hazırlık Rehberi](docs/sinav-hazirlik/kegm-basvuru.md) dosyasını inceleyin.

---

## 3. Temel RF ve Elektronik Kavramları
Haberleşmenin mantığını kavramak için şu temel yapı taşlarını anlamak gerekir:

### Frekans Bantları
- **VHF (144-146 MHz):** Yerel haberleşme, şehir içi röleler.
- **UHF (430-440 MHz):** Kısa menzilli, bina içi ve engellere karşı dayanıklı.
- **HF (3-30 MHz):** Kıtalararası haberleşme (İyonosfer yansıması).

### Temel Formüller
- **Ohm Kanunu:** $V = I \times R$ (Voltaj = Akım x Direnç)
- **Güç:** $P = V \times I$ (Watt = Voltaj x Akım)
- **Anten Boyu:** $L = 142.5 / f$ (Metre = 1/2 dalga boyu dipol için sabit / Frekans)

### SWR (Standing Wave Ratio)
Anten verimliliği için kritiktir. 1.0 ile 1.5 arası mükemmeldir. 2.0 üzerindeki değerler cihazın son çıkış katına zarar verebilir.

---

## 4. Donanım ve Sistem Seçimi
Bir sistem mimarı bakış açısıyla ilk istasyon kurulumunuz:

### Telsiz Çeşitleri
1.  **El Telsizleri (HT):** Baofeng (Başlangıç), Yaesu (Pro), Icom (Prestij).
2.  **Mobil/Sabit Cihazlar:** Arabada veya evde kullanılan, daha yüksek güçlü cihazlar.
3.  **HF Telsizler:** Kıtalararası haberleşme için kullanılan üniteler.

### Anten ve Kablolama
- **Dipol Antenler:** En basit ve etkili tel antenler.
- **Yagi-Uda:** Yönlü, dar açılı ama çok uzak menzilli antenler.
- **Kablolar:** RG-58 (Kısa mesafe), RG-213 (Düşük kayıplı, profesyonel).

---

## 5. Operatörlük Etiği ve Q Kodları
Havada bir düzen vardır ve bu düzen "Amatörlük Ruhu" (HAM Spirit) ile korunur.

*   **Çağrı İşareti (Callsign):** Türkiye için **TA** (A Sınıfı), **TB** (B Sınıfı), **TC** (Özel Günler). Örn: TA2XYZ.
*   **Q Kodları:** 
    *   **QSL:** Anlaşıldı / Kartımı gönderdim.
    *   **QSO:** Haberleşme / Görüşme.
    *   **QRZ:** Kim çağırıyor?
    *   **QTH:** Bulunduğum yer (Konum).
*   **Fonetik Alfabe:** A=Alpha, B=Bravo, C=Charlie... (Zor koşullarda harfleme için).

---

## 6. Dijital Modlar ve Yazılım Tabanlı Radyo (SDR)
Geleneksel telsizciliğin modern yazılım dünyası ile buluştuğu nokta:

- **SDR (Software Defined Radio):** Bir RTL-SDR dongle ile spektrumu bilgisayar üzerinden görselleştirip dinlemek.
- **Dijital Ses (Digital Voice):** DMR, D-Star ve C4FM protokolleri ile kristal netliğinde uzun mesafe ses iletimi.
- **FT8 / FT4:** Zayıf sinyal modları. Bilgisayar yardımıyla sadece sinyal-gürültü oranına odaklanarak dünyanın öbür ucuyla metinleşme.
- **Siber Güvenlik:** RF sinyallerinin kriptolanması (amatör telsizde yasaktır ancak deneysel amaçlı teknikler mevcuttur) ve protokol analizi.

---

## 7. İşletme Rehberleri: QSO ve Sayısal Dünyalar
Havada nasıl konuşulur? Dijital sistemler nasıl kurulur?

- **QSO Prosedürü:** İlk genel çağrınızdan (CQ) görüşmeyi sonlandırmaya kadar adım adım rehber. ([Detaylar için tıklayın](docs/isletme/qso-proseduru.md))
- **Sayısal Modlar:** DMR, C4FM ve EchoLink dünyasına giriş yapın. ([Detaylar için tıklayın](docs/isletme/sayisal-modlar.md))
- **Sinyal Raporu (RST):** Bir istasyona nasıl rapor vereceğinizi öğrenin.

---

## 8. İleri Seviye: Afet ve Uydu Haberleşmesi
Amatör telsizcilik sadece bir hobi değil, aynı zamanda hayati bir yetenektir.

- **Afet Haberleşmesi:** Şebeke çöktüğünde "Go-Kit" çantanızla sahaya inip iletişimi nasıl koordine edeceğinizi öğrenin. ([Detaylar için tıklayın](docs/teknik/afet-haberlesmesi.md))
- **Uydu Takibi:** Elinizdeki basit bir el telsizi ve Yagi antenle ISS (Uluslararası Uzay İstasyonu) üzerinden dünyanın öbür ucuyla görüşün. ([Detaylar için tıklayın](docs/teknik/uydu-haberlesmesi.md))
- **Soru Bankası:** Sınava hazırlananlar için en sık çıkan soruların detaylı çözümleri. ([Detaylar için tıklayın](docs/sinav-hazirlik/soru-bankasi-detay.md))

---

## 9. Katkıda Bulunma
Bu rehber topluluğun katkılarıyla büyümektedir. Eğer:
- Yeni bir anten projeniz varsa,
- Sınav için hazırladığınız özel notlar varsa,
- Teknik bir hatayı düzeltmek istiyorsanız;

Lütfen [Katkı Rehberi](.github/CONTRIBUTING.md) belgesini inceleyin ve bir **Pull Request** gönderin.

---

<div align="center">

**"Amatör Telsizcilik, teknoloji ile hayal gücünün havada buluşmasıdır."**
<sub>73's! (Amatör telsizcilik selamı ile...)</sub>

</div>

---

### Nasıl Kullanılır? (Geliştirici Notu)
Bu içeriği direkt olarak klonlayabilir veya kendi deponuzda şu komutlarla başlatabilirsiniz:

```bash
git clone https://github.com/arch-yunus/Amator-Telsiz-Rehberi.git
cd Amator-Telsiz-Rehberi
python scripts/exam_simulator.py  # Sınav simülatörünü çalıştır
python scripts/q_kod_egitici.py   # Q kodlarını ve fonetik alfabeyi öğren
python scripts/rst_rapor_uretici.py # Sinyal raporu vermeyi pratik et
```
