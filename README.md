![Amateur Radio Guide Header](assets/header.png)

<div align="center">

# 📡 Amatör Telsiz Rehberi (A-Z Ansiklopedik Arşiv)
**Türkiye'nin En Kapsamlı, Profesyonel ve Açık Kaynaklı Amatör Telsiz Bilgi Bankası**

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-yellow.svg)](LICENSE)
[![Katkı Bekleniyor](https://img.shields.io/badge/PR'lar-Bekleniyor-blue.svg)](.github/CONTRIBUTING.md)
[![Radyo Standartları](https://img.shields.io/badge/Radyo-IARU_Region_1-orange.svg)](docs/frekanslar/band-plani.md)
[![Durum](https://img.shields.io/badge/Durum-Aktif_Geli%C5%F1me-green.svg)](https://github.com/arch-yunus/Amator-Telsiz-Rehberi)

[📘 Nedir?](#1-amatör-telsizcilik-nedir) • [🚀 Hazırlık](#2-lisans-süreci-ve-sınav-hazırlığı-kegm) • [📻 Teknik](#3-temel-rf-ve-elektronik-kavramları) • [🗺️ Bölgeler](#4-türkiye-amatör-telsiz-bölgeleri) • [📖 Sözlük](#9-telsizcilik-terimleri-sözlüğü)

</div>

---

 Bu depo, amatör telsizcilik dünyasına yeni adım atacak meraklılardan deneyimli operatörlere kadar herkes için "İsviçre Çakısı" tadında bir başvuru kaynağıdır. Sınav sürecinden ileri RF teorisine, afet haberleşmesinden uydu takibine kadar her şeyi tek bir sayfada bulabilirsiniz.

---

## 📑 İçindekiler
* [1. Amatör Telsizcilik Nedir?](#1-amatör-telsizcilik-nedir)
* [2. Lisans Süreci ve Sınav Hazırlığı (KEGM)](#2-lisans-süreci-ve-sınav-hazırlığı-kegm)
* [3. Temel RF ve Elektronik Kavramları](#3-temel-rf-ve-elektronik-kavramları)
* [4. Türkiye Amatör Telsiz Bölgeleri (TA1-TA9)](#4-türkiye-amatör-telsiz-bölgeleri)
* [5. Donanım ve Sistem Seçimi](#5-donanım-ve-sistem-seçimi)
* [6. Operatörlük Etiği ve Q Kodları](#6-operatörlük-etiği-ve-q-kodları)
* [7. Uluslararası Fonetik Alfabe Tablosu](#7-uluslararası-fonetik-alfabe-tablosu)
* [8. İşletme Rehberleri: QSO ve Sayısal Dünyalar](#8-işletme-rehberleri-qso-ve-sayısal-dünyalar)
* [9. Telsizcilik Terimleri Sözlüğü](#9-telsizcilik-terimleri-sözlüğü)
* [10. İleri Seviye: Afet ve Uydu Haberleşmesi](#10-ileri-seviye-afet-ve-uydu-haberleşmesi)
* [11. Problem Çözme (Troubleshooting)](#11-problem-çözme-troubleshooting)

---

## 1. Amatör Telsizcilik Nedir?
Amatör telsizcilik (HAM Radio), elektromanyetik spektrumu ticari olmayan amaçlarla kullanabilme yetisidir. Bir hobiden öte, teknik bir araştırma sahası ve toplumsal bir görevdir.

*   **HAM Spirit:** Amatörler her zaman birbirine yardım eder, kibardır ve gelişim odaklıdır.
*   **Acil Durumlar:** Telefon hatları kesildiğinde (deprem, sel vb.) kesintisiz iletişim kanallarını amatörler kurar.
*   **Teknik Merak:** Kendi antenini, kendi telsiz devresini tasarlamak bu hobinin özüdür.

---

## 2. Lisans Süreci ve Sınav Hazırlığı (KEGM)
Türkiye'de yasal operatör olmak için Kıyı Emniyeti sınavını geçmelisiniz.

### Belge Sınıfları Detayı
| Sınıf | Baraj Puanı | Yetkiler | Önerilen Profil |
| :---: | :---: | :--- | :--- |
| **A Sınıfı** | 75+ | Tüm bantlar (HF/VHF/UHF), kW seviyesinde çıkış gücü. | Ciddi meraklılar ve teknik operatörler. |
| **B Sınıfı** | 60-74 | VHF/UHF tam, HF kısıtlı. | Standart kullanıcılar ve yerel operatörler. |
| **C Sınıfı** | 40-59 | VHF/UHF kısıtlı güç, SWL (Dinleyici) odaklı. | Yeni başlayanlar ve sadece dinlemek isteyenler. |

> [!TIP]
> Sınava hazırlanırken [Soru Bankası Detaylarımıza](docs/sinav-hazirlik/soru-bankasi-detay.md) mutlaka göz atın.

---

## 3. Temel RF ve Elektronik Kavramları
RF (Radyo Frekansı) dünyasında "Sihirli" üçlü: **Frekans - Dalga Boyu - Güç**.

- **Dalga Boyu (λ):** Işık hızı / Frekans. (Örn: 145 MHz için dalga boyu 2 metredir.)
- **Harmonikler:** Ana frekansın tam katlarında oluşan (istenmeyen) yayınlar. Düşük kaliteli telsizlerde büyük bir sorundur.
- **Kazanç (Gain):** Bir antenin sinyali ne kadar "odakladığının" ölçüsüdür (dBi/dBd cinsinden).

### Kritik Formüller Tablosu
| Kavram | Formül | Açıklama |
| :--- | :---: | :--- |
| **Ohm Kanunu** | $V = I \times R$ | Voltaj, Akım ve Direnç ilişkisi. |
| **Güç (Watt)** | $P = V \times I$ | Cihazın güç tüketimi / çıkışı. |
| **Anten Boyu** | $142.5 / f$ | 1/2 dalga dipol toplam tel boyu. |

---

## 4. Türkiye Amatör Telsiz Bölgeleri
Türkiye dokuz (1-9) ana bölgeye ayrılmıştır. Çağrı işaretindeki rakam bu bölgeyi temsil eder. (Örn: TA**2**ABC -> Ankara Bölgesi)

```text
       __________________________________________________
      /  TA1 (İst-Avr, Edirne)      | TA2 (İst-And, Ankara) \
     /                              |                        \
    / TA3 (İzmir, Balıkesir)        | TA4 (Antalya, Isparta)  \
   /                                |                          \
  / TA9 (Doğu Anadolu)              | TA8 (GDA, Gaziantep)      \
 /__________________________________|____________________________\
    TA5 (Adana, Mersin) | TA6 (Orta-Karadeniz) | TA7 (D.Kdz)
```

---

## 5. Donanım ve Sistem Seçimi
İlk telsiziniz bir "Baofeng" mi olmalı yoksa bir "Yaesu" mu?

*   **Alıcı Hassasiyeti (Sensitivity):** Telsiziniz zayıf sinyalleri ne kadar "duyabiliyor"?
*   **Seçicilik (Selectivity):** Yan yana iki frekanstaki sinyalleri birbirinden ne kadar ayırabiliyor?
*   **Filtreler:** Dijital (DSP) filtreler, gürültüyü (noise) temizlemede kritik öneme sahiptir.

---

## 6. Operatörlük Etiği ve Q Kodları
Haberleşmede hız ve kısalık için **Q Kodları** kullanılır.

| Kod | Soru Anlamı | Cevap/Bilgi Anlamı |
| :---: | :--- | :--- |
| **QSL** | Anlaşıldı mı? | Anlaşıldı / Kartımı gönderdim. |
| **QTH** | Konumunuz nedir? | Konumum [YER]. |
| **QSY** | Frekans değişelim mi? | Frekans değişiyorum. |
| **QRZ** | Beni kim çağırıyor? | Sizi [ÇAĞRI İŞARETİ] çağırıyor. |
| **QSO** | Görüşme yapabilir miyiz? | Görüşme / Haberleşme başladı. |
| **QSB** | Sinyalim sönümleniyor mu? | Sinyalinizde fading (sönümlenme) var. |

---

## 7. Uluslararası Fonetik Alfabe Tablosu
Zorlu koşullarda harfleme için mutlaka bu standart kullanılmalı:

| Harf | Fonetik | Harf | Fonetik |
| :---: | :--- | :---: | :--- |
| **A** | Alpha | **N** | November |
| **B** | Bravo | **O** | Oscar |
| **C** | Charlie | **P** | Papa |
| **D** | Delta | **Q** | Quebec |
| **E** | Echo | **R** | Romeo |
| **F** | Foxtrot | **S** | Sierra |
| **G** | Golf | **T** | Tango |
| **H** | Hotel | **U** | Uniform |
| **I** | India | **V** | Victor |
| **J** | Juliett | **W** | Whiskey |
| **K** | Kilo | **X** | X-ray |
| **L** | Lima | **Y** | Yankee |
| **M** | Mike | **Z** | Zulu |

---

## 8. İşletme Rehberleri: QSO ve Sayısal Dünyalar
- **QSO Prosedürü:** Doğru çağrı yapma, sinyal raporu verme ve kapanış usulleri. ([Detaylar](docs/isletme/qso-proseduru.md))
- **DMR / Sayısal:** TalkGroup (TG), Slot ve Color Code kavramları. ([Detaylar](docs/isletme/sayisal-modlar.md))

---

## 9. Telsizcilik Terimleri Sözlüğü
- **Squelch (Susturma):** Arka plan gürültüsünü kesen eşik ayarı.
- **Offset (Vardiya):** Röle giriş ve çıkış frekansları arasındaki fark. (VHF'de -0.600 MHz)
- **Duplex:** Aynı anda dinleme ve gönderme yapabilme. (Röleler duplex çalışır.)
- **Simplex:** Tek bir frekans üzerinden doğrudan cihazdan cihaza görüşme.
- **RPT (Repeater):** Sinyali alıp yükselterek tekrar yayınlayan röle cihazı.

---

## 10. İleri Seviye: Afet ve Uydu Haberleşmesi
- **Güneş Döngüsü (Solar Cycle):** 11 yıllık periyotlar halinde güneş lekelerinin artması, HF bantlarını (özellikle 10m ve 20m) tüm dünyaya açar.
- **Afet Haberleşmesi:** Acil Durum Çantası (Go-Kit) ve Net Disiplini. ([Detaylar](docs/teknik/afet-haberlesmesi.md))
- **Uydu Takibi:** Alçak yörünge (LEO) amatör uyduları üzerinden haberleşme. ([Detaylar](docs/teknik/uydu-haberlesmesi.md))

---

## 11. Problem Çözme (Troubleshooting)

| Sorun | Olası Neden | Çözüm |
| :--- | :--- | :--- |
| **Ses gitmiyor** | Ton (CTCSS) yanlış veya kapalı. | Rölenin gerektirdiği tonu ayarlayın (Örn: 88.5). |
| **Karşı taraf uzak** | Anten boyu (SWR) uyumsuz. | Anten boyunu SWR ile ölçerek ayarlayın. |
| **Cihaz ısınıyor** | Yüksek güçte uzun süre mandal. | Çıkış gücünü (Power) düşürün (QRP deneyin). |
| **Ses "cıyak" geliyor** | Modülasyon uyumsuz (SSB/FM). | Modunuzu kontrol edin (FM için standart LS/HI). |

---

## 🤝 Katkıda Bulunma
Bu rehber topluluğun katkılarıyla büyümektedir. Lütfen bir **Pull Request** gönderin veya bir **Issue** açın.

---

<div align="center">

**"Amatör Telsizcilik, teknoloji ile hayal gücünün havada buluşmasıdır."**
<sub>73's! (Amatör telsizcilik selamı ile...)</sub>

</div>

---

### Hızlı Kurulum ve Kullanım
```bash
git clone https://github.com/arch-yunus/Amator-Telsiz-Rehberi.git
cd Amator-Telsiz-Rehberi
python scripts/exam_simulator.py  # Sınav simülatörünü çalıştır
python scripts/q_kod_egitici.py   # Eğitim araçlarını başlat
```
