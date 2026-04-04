# 📻 Yazılım Tabanlı Radyo (SDR) Rehberi

SDR (Software Defined Radio), geleneksel donanımsal radyoların yerine bilgisayar yazılımı ve basit bir dongle kullanarak spektrumu dinlemenizi, analiz etmenizi ve kaydetmenizi sağlar.

---

## 🛠️ SDR Donanımları: Hangisini Almalı?

1.  **RTL-SDR (v3/v4):** Başlangıç için altın standarttır. Ucuzdur, 500 kHz - 1.7 GHz arasını dinleyebilir.
2.  **Nooelec NESDR:** Daha kompakt ve stabil termal yapıya sahiptir.
3.  **Airspy / HackRF One:** Daha geniş bant genişliği ve HackRF durumunda "gönderme" (TX) yeteneği sunan profesyonel cihazlardır.

---

## 💻 Yazılım Kurulumu

### Windows: SDRSharp (Airspy)
- [Airspy.com](https://airspy.com) üzerinden `sdrsharp-x86.zip` dosyasını indirin.
- Klasöre çıkarın ve `install-rtlsdr.bat` dosyasını yönetici olarak çalıştırın (Bu, `zadig.exe` ve sürücüleri getirir).
- **Zadig:** Telsizi takın, "List All Devices" deyin, "Bulk-In, Interface (Interface 0)" seçin ve sürücüyü **WinUSB** olarak güncelleyin.
- SDRSharp'ı açın, "Source" olarak "RTL-SDR USB" seçin ve "Play"e basın.

### Linux: GQRX
- Terminalden yükleyin: `sudo apt install gqrx-sdr`
- Cihazınızı takın ve GQRX'i başlatın. "I/O Devices" kısmından RTL-SDR seçiminizi yapın.

---

## 📡 SDR ile Neler Yapılabilir?

- **Spektrum Analizi:** Frekanslardaki anlık yoğunluğu (Waterfall) görsel olarak görün.
- **Dijital Mod Dekoder:** SDR'den gelen sesi bir "Visual Cable" (Sanal Kablo) ile MMSSTV veya WSJT-X yazılımlarına aktarıp dijital verileri çözün.
- **Hava Durumu Uyduları:** NOAA uydularından gelen sinyalleri 137 MHz'de yakalayıp bulut haritası oluşturun.
- **Uçak Takibi (ADS-B):** 1090 MHz bandında uçakların konumlarını harita üzerinde canlı izleyin.

---

## 💡 İpucu: PPM Kalibrasyonu
Ucuz SDR'ler ısındıkça frekansta kayma yapabilir. Kalibrasyon için bildiğiniz sabit bir frekansı (Örn: Yerel bir FM Radyosu veya NOAA uydusu) baz alarak "Frequency Correction (ppm)" ayarını (Örn: 1-2 ppm) değiştirin.

**73! Spektrumun derinliklerinde iyi keşifler.**
