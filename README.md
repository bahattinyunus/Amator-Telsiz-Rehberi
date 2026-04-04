![Amateur Radio Guide Header](assets/header.png)

<div align="center">

# 📡 Amatör Telsiz Rehberi (Türkiye Master Handbook)
**Türkiye'nin En Nitelikli, Akademik Derinlikli ve Açık Kaynaklı Amatör Telsiz Dijital Akademisi**

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-yellow.svg)](LICENSE)
[![Katkı Bekleniyor](https://img.shields.io/badge/PR'lar-Bekleniyor-blue.svg)](.github/CONTRIBUTING.md)
[![Radyo Standartları](https://img.shields.io/badge/Radyo-IARU_Region_1-orange.svg)](docs/frekanslar/band-plani.md)
[![Durum](https://img.shields.io/badge/Durum-Aktif_Geli%C5%F1me-green.svg)](https://github.com/arch-yunus/Amator-Telsiz-Rehberi)

[📘 Nedir?](#1-amatör-telsizcilik-nedir) • [📜 Tarihçe](#2-türkiye-amatör-telsiz-tarihçesi) • [🚀 Hazırlık](#3-lisans-süreci-ve-sınav-hazırlığı-kegm) • [📻 İleri Teknik](#4-iyonosfer-ve-sinyal-yayılım-fiziği) • [⚠️ Güvenlik](#11-güvenlik-topraklama-ve-insan-sağlığı) • [🗺️ Yol Haritası](#13-proje-yol-haritası-roadmap)

<div align="right">
  🌍 <b><a href="README_EN.md">English Version Available</a></b>
</div>

</div>

---

> [!CAUTION]
> **GÜVENLİK UYARISI:** Amatör telsizcilikte yüksek voltaj (AC) ve radyo frekans enerjisi (RF) ile çalışılır. Yanlış uygulamalar elektrik çarpmasına, yangına veya doku hasarına neden olabilir. Lütfen [Güvenlik ve Topraklama](#11-güvenlik-topraklama-ve-insan-sağlığı) bölümünü okumadan istasyon kurmayın.

---

 Bu depo, amatör telsizcilik dünyasına sadece "mandal basmak" için değil, radyo dalgalarının fiziğini anlamak, tarihsel köklerine inmek ve profesyonel bir istasyon mimarı olmak isteyenler için tasarlanmış bir **Master Handbook**'tur. 

---

## 📑 İçindekiler
* [1. Amatör Telsizcilik Nedir?](#1-amatör-telsizcilik-nedir)
* [2. Türkiye Amatör Telsiz Tarihçesi (Zaman Çizelgesi)](#2-türkiye-amatör-telsiz-tarihçesi)
* [3. Lisans Süreci ve Sınav Hazırlığı (KEGM)](#3-lisans-süreci-ve-sınav-hazırlığı-kegm)
* [4. İyonosfer ve Sinyal Yayılım Fiziği (Gök Dalgası Teoremi)](#4-iyonosfer-ve-sinyal-yayılım-fiziği)
* [5. Anten Mühendisliği ve Polerizasyon Teorisi](#5-anten-mühendisliği-ve-polerizasyon-teorisi)
* [6. İstasyon Kurulum Mimarisi (Giriş'ten Pro'ya)](#6-istasyon-kurulum-mimarisi)
* [7. Sayısal (Digital) Modlar ve BM Ağ Yapısı](#7-sayısal-digital-modlar-ve-bm-ağ-yapısı)
* [8. Yazılım Tabanlı Radyo (SDR) Teknolojileri](#8-yazılım-tabanlı-radyo-sdr-teknolojileri)
* [9. Kendin Yap (DIY) Anten Laboratuvarı](#9-kendin-yap-diy-anten-laboratuvarı)
* [10. Mors Alfabesi (CW) ve İşitsel Eğitim](#10-mors-alfabesi-cw-ve-işitsel-eğitim)
* [11. Telsiz Programlama (CHIRP) Rehberi](#11-telsiz-programlama-chirp-rehberi)
* [12. Operatörlük Etiği, Q Kodları ve Alfabe](#12-operatörlük-etiği-q-kodları-ve-alfabe)
* [13. Telsizcilik Terimleri Sözlüğü (Genişletilmiş)](#13-telsizcilik-terimleri-sözlüğü)
* [14. Güvenlik, Topraklama ve İnsan Sağlığı](#14-güvenlik-topraklama-ve-insan-sağlığı)
* [15. Arıza Giderme ve Teknik Çözümler](#15-arıza-giderme-ve-teknik-çözümler)
* [16. Proje Yol Haritası (Roadmap)](#16-proje-yol-haritası-roadmap)

---

## 1. Amatör Telsizcilik Nedir?
Amatör telsizcilik, elektromanyetik spektrumun "bilimsel deney", "kişisel gelişim" ve "haberleşme desteği" amacıyla ticari olmayan kullanımıdır. Bir telsiz amatörü (HAM), teknolojiyi kullanan değil, onu anlayan ve geliştirendir.

---

## 2. Türkiye Amatör Telsiz Tarihçesi
Türkiye'de bu hobi, yasal engellerden bugünlere büyük mücadelelerle gelmiştir.

| Yıl | Önemli Gelişme | Sonuç / Etki |
| :--- | :--- | :--- |
| **1937** | 3222 Sayılı Telsiz Kanunu | Amatör telsizcilik faaliyetleri tamamen yasaklandı. |
| **1962** | **TRAC Kuruluşu** | Dr. Bedii Ezgi önderliğinde Türkiye Radyo Amatörleri Cemiyeti kuruldu. |
| **1965** | IARU Üyeliği | TRAC, Uluslararası Amatör Radyo Birliği'ne (IARU) resmen dahil oldu. |
| **1982** | Büyük Çaba | Amatör telsizciliğin serbest bırakılması için yoğun lobi çalışmaları. |
| **1983** | **2813 Sayılı Kanun** | Türk tarihinde ilk kez amatör telsizcilik yasal bir zemine oturdu. |
| **1999** | Marmara Depremi | Amatörlerin afet haberleşmesindeki kritik rolü tüm dünya tarafından anlaşıldı. |
| **2023** | Kahramanmaraş Depremi | Bölgedeki tek kesintisiz haberleşme ağı amatörler tarafından kuruldu. |

---

## 3. Lisans Süreci ve Sınav Hazırlığı (KEGM)
Türkiye'de amatör telsizcilik belgesi Kıyı Emniyeti Genel Müdürlüğü (KEGM) tarafından e-Devlet üzerinden verilir.

### 📅 2026 Tahmini Ücretler
| İşlem | Sivil | Öğrenci/Engelli |
| :--- | :---: | :---: |
| **Sınav Ücreti** | 1.022 TL | 510 TL |
| **Belge Ücreti** | 1.276 TL | 638 TL |

- **Nasıl Başvurulur?** e-Devlet üzerinden MEB veya KEGM sistem seçimi ile.
- **Sınav Barajları:** A Sınıfı (75+), B Sınıfı (60-74), C Sınıfı (40-59).
- **Detaylı Rehber:** Tüm süreci (Ödeme, Şifre, Çağrı İşareti) adım adım öğrenmek için **[Lisans Alma Master Rehberi'ni](docs/sinav-hazirlik/lisans-alma-rehberi.md)** inceleyin.

### Sınıf Farkları ve Maksimum Güçler
- **A Sınıfı:** Tüm HF/VHF/UHF bantları. Maksimum 400W (bazı durumlarda kW) çıkış gücü. Teknik ve mevzuatta derin uzmanlık gerektirir.
- **B Sınıfı:** VHF/UHF tam yetki, HF kısıtlı (Örn: 7MHz, 14MHz). Maksimum 75W çıkış gücü.
- **C Sınıfı:** Sadece VHF/UHF. Maksimum 5W (QRP seviyesi). Giriş segmentidir.

---

## 4. İyonosfer ve Sinyal Yayılım Fiziği
Kısa dalga (HF) haberleşmesinin temeli iyonosfer tabakasına dayanır.

### İyonosfer Katmanları
1.  **D Katmanı (En Alt):** Sadece gündüzleri vardır. Radyo dalgalarını yansıtmaktan ziyade **yutar (absorbe eder)**. Bu yüzden gündüzleri 80m ve 160m bantları "kapalı" gibidir.
2.  **E Katmanı:** Gündüzleri daha yoğundur. "Sporadik-E" adı verilen ani iyonlaşmalarla VHF (2m) bandında binlerce kilometrelik görüşmeler (tropo-scatter) sağlayabilir.
3.  **F Katmanı (Ayna):** En yüksek ve en önemli katmandır. 
    - **F1 ve F2:** Gündüzleri ikiye ayrılır, geceleri birleşir. 
    - **DX Haberleşmesi:** Sinyalin iyonosferden sekip dünyaya geri dönmesi (Skip) bu katman sayesinde olur.

### Güneş Döngüsü (Solar Cycle)
Güneş, yaklaşık 11 yılda bir manyetik aktivite döngüsü yaşar. **Sunspot Number (SSN)** ne kadar yüksekse, atmosfere çarpan fotonlar iyonosferi o kadar "sertleştirir" ve sinyalleriniz o kadar uzağa gider.

---

## 5. Anten Mühendisliği ve Polerizasyon Teorisi
Antenler, enerjiyi uzaya "enjekte eden" transdüserlerdir.

### Polarizasyon Kaybı
- **Dikey (Vertical):** El telsizleri ve araç antenleri için standarttır.
- **Yatay (Horizontal):** HF uzun mesafe haberleşmesinde gürültüyü (QRN) azaltmak için kullanılır.
- **Kritik:** Dikey yayın yapan bir istasyonu yatay bir antenle dinlemek, sinyalde **-20 dB** (yaklaşık 100 kat) kayba neden olabilir!

### Balun ve Empedans
Telsizinizin çıkış empedansı 50 Ohm iken, anteniniz 300-600 Ohm olabilir. 
- **Balun (1:1):** Dengeli (Anten) ile Dengelenmemiş (Telsiz) hatları birleştirir.
- **Unun (9:1):** Rastgele boydaki tel antenlerin (Long-wire) empedansını uygunlaştırır.

---

## 6. İstasyon Kurulum Mimarisi
İstasyonunuz evinizdeki "İletişim Üssü"dür.

| Seviye | Temel Bileşenler | Amaç |
| :---: | :--- | :--- |
| **Giriş / SWL** | RTL-SDR Dongle + PC + Basit Tel Anten | Dinleme odaklı, spektrum analizi. |
| **Orta (VHF/UHF)** | Mobil Telsiz (25W-50W) + Slim-Jim Anten + 20A Sw. Mode Güç Kaynağı | Bölgesel röleler ve Afet haberleşmesi. |
| **Pro (HF/DX)** | SDR HF Telsiz (IC-7300 vb.) + Tuner + Yagi/Dipol Anten + RF Filtreleme | Kıtalararası haberleşme ve Dijital modlar. |

---

## 7. Türkiye Amatör Telsiz Bölgeleri
Çağrı işaretleri bölge kodlarıyla (1-9) tanımlanır.

```text
  [1] İst-Avr/Trakya | [2] İst-And/Ankara | [3] İzmir/Ege
  [4] Antalya/Akdeniz | [5] Adana/İç-And  | [6] Samsun/Kdz
  [7] Trabzon/D.Kdz   | [8] Antep/GDA     | [9] Erzurum/Doğu
```

---

## 8. Sayısal (Digital) Modlar ve BM Ağ Yapısı
- **DMR (Digital Mobile Radio):** Zaman Bölmeli Çoklu Erişim (TDMA) kullanır. Bir frekansta **Slot 1 (Dünya)** ve **Slot 2 (Yerel)** olarak iki görüşme barındırır.
- **BrandMeister (BM):** Dünya genelindeki binlerce dijital röleyi internet üzerinden birbirine bağlayan "Sinyal Yönlendirme" sunucusudur.

---

## 8. Yazılım Tabanlı Radyo (SDR) Teknolojileri
Geleneksel donanımların yazılımla buluştuğu nokta: Spektrum Analizi.

- **RTL-SDR Kurulumu:** Windows ve Linux üzerinde SDRSharp/GQRX yapılandırması. ([Detaylar için tıklayın](docs/teknik/sdr-rehberi.md))
- **ADS-B ve Uydu:** Hava durumu ve uçak takibi için teknik yönergeler.

---

## 9. Kendin Yap (DIY) Anten Laboratuvarı
Kendi anteninizi inşa edin ve yüksek verimlilikte görüşmeler yapın.

- **Slim-Jim (VHF/UHF):** Düşük açılı mükemmel bir yerel anten tasarımı. ([Detaylar için tıklayın](docs/teknik/diy-anten-laboratuvari.md))
- **Tape Measure Yagi:** Uydu avcılığı için şerit metreden katlanabilir anten yapımı.
- **Dijital Arayüz:** Bilgisayarınızı telsize izole bir şekilde bağlayın. ([Detaylar için tıklayın](docs/teknik/dijital-arayuz-yapimi.md))

---

## 10. Mors Alfabesi (CW) ve İşitsel Eğitim
Mors alfabesi, amatör telsizciliğin "müzikal" dili ve her koşulda çalışan en güvenilir modudur.

- **Ritim Odaklı Öğrenme:** Nokta-çizgi tablosuna bakmak yerine "ritmi" dinleyerek öğrenin. ([Detaylar için tıklayın](docs/teknik/mors-alfabesi.md))
- **IARU Standartları:** Uluslararası geçerliliği olan CW kısaltmaları ve Mors tablosu.

---

## 9. Telsiz Programlama (CHIRP) Rehberi
Baofeng ve benzeri cihazları manuel olarak değil, bilgisayarla saniyeler içinde programlayın.

- **CHIRP Yazılımı:** Tüm telsizlerinizi tek bir liste üzerinden yönetin. ([Detaylar için tıklayın](docs/teknik/telsiz-programlama.md))
- **CSV Aktarımı:** Onlarca röle frekansını tek tıkla cihazınıza yükleyin.

---

## 10. Operatörlük Etiği, Q Kodları ve Alfabe
Profesyonel operatörlük, kısa ve öz konuşmayı gerektirir.

| Kısaltma | Açılımı / Anlamı |
| :---: | :--- |
| **73** | Saygı ve Sevgilerimle (Görüşme sonu). |
| **88** | Sevgiler (Genellikle aile içi veya kadın amatörler arası). |
| **DX** | Uzak Mesafe (Kıtalararası). |
| **HAM** | İngilizce'de "Amatör Telsizci" argosu. |
| **SK** | Silent Key (Vefat etmiş amatör telsizci). |

---

## 10. Telsizcilik Terimleri Sözlüğü
- **SWR (Standing Wave Ratio):** Anten verimliliğini gösteren Duran Dalga Oranı.
- **RST:** Readability, Strength, Tone (Sinyal raporlama).
- **RF Gain:** Alıcı katındaki hassasiyetin elle ayarlanması.
- **Squelch:** Ses duyulmadığında can sıkıcı gürültüleri kesen eşik ayarı.
- **Mandal (PTT):** Push-To-Talk (Bas-Konuş) düğmesi.

---

## 11. Güvenlik, Topraklama ve İnsan Sağlığı
Sinyal gücünden önce kendi güvenliğinizi sağlayın.

- **Elektriksel Güvenlik:** Cihazların şasilerinden toprağa sağlam bağlantı. ([Detaylar için tıklayın](docs/teknik/guvenlik-ve-topraklama.md))
- **RF Maruziyeti:** Antenlerin insan yaşam alanlarından güvenli uzaklığı.
- **Yıldırım Koruması:** Lightning Arrester ve fırtınada kablo ayırma.
- **SWR ve Güç Kaybı:** Kablo kayıp tabloları ve verimlilik analizi. ([Detaylar için tıklayın](docs/teknik/swr-ve-kayiplar.md))

---

## 12. Arıza Giderme ve Teknik Çözümler
- **Cihaz Sürekli Isınıyor:** SWR değerinizi kontrol edin. Anten geri yansıyan enerjiyi ısıya dönüştürüyor olabilir.
- **Ses "Telsiz Gibi" Değil, Çok Boğuk:** Devrenizde EMI paraziti olabilir; kablolara ferrit nüve ekleyin.
- **Röle Açılmıyor:** Offset ayarınızın (+ veya -) doğru olduğundan ve 88.5 gibi CTCSS tonunuzun açık olduğundan emin olun.

---

## 13. Proje Yol Haritası (Roadmap)
Bu projenin gelecek hedefleri ve tamamlanan aşamaları için [ROADMAP.md](ROADMAP.md) dosyasını inceleyebilirsiniz.

---

## 🤝 Katkıda Bulunma
Bu akademik ve teknik rehber topluluğun katkılarıyla yaşamaktadır. Lütfen bir **Pull Request** göndererek veya **Issue** açarak bilgiyi çoğaltın.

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
python scripts/exam_simulator.py      # Sınav simülatörünü çalıştır
python scripts/grid_hesaplayici.py    # Konumunuzu Grid locator'a dönüştür
python scripts/mors_egitici.py        # Mors ritimlerini öğren (Yeni!)
python scripts/q_kod_egitici.py       # Q kodlarını ve fonetik alfabeyi öğren
```
