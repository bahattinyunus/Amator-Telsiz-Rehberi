# 🛰️ Amatör Telsiz Uydu Haberleşmesi (Satellite Tracking)

Amatör uydular, dünyanın her yerindeki amatörlerin birbirleriyle uzun mesafe (DX) görüşmeler yapmasını sağlayan "uzaydaki röleler"dir.

---

## 🏗️ Temel Kavramlar

### 1. Uplink ve Downlink
Uydu üzerinden haberleşirken iki farklı frekans kullanılır.
- **Uplink:** Sizin telsizden uyduya sinyal gönderdiğiniz frekans.
- **Downlink:** Uydunun sinyalleri dünyaya geri gönderdiği ve sizin dinlediğiniz frekans.

### 2. Doppler Etkisi (Kayma)
Uydu size çok yüksek hızla yaklaşıp uzaklaştığı için frekans değerleri sürekli değişir.
- **Yaklaşırken:** Downlink frekansı normalden daha yüksek duyulur.
- **Uzaklaşırken:** Downlink frekansı normalden daha düşük duyulur.
- **VFO Kontrolü:** Telsizinizin VFO (Değişken Frekanslı Osilatör) özelliğini kullanarak frekansı elle (örneğin 5 kHz'lik adımlarla) ayarlı tutmalısınız.

---

## 🛠️ Gerekli Ekipman

- **Çift Bantlı (VHF/UHF) El Telsizi:** Bir banttan dinlerken diğerinden gönderme yapabilen (Full Duplex) bir cihaz önerilir.
- **Yönlü Anten (Yagi):** El tipi 2-3 elemanlı bir Yagi anten, sinyali uyduya tam olarak odaklamanızı sağlar.
- **Takip Yazılımları:**
    - **Android/iOS:** Heavens-Above, ISS Detector, Look4Sat.
    - **PC:** Gpredict, Orbitron.

---

## 📡 Popüler Amatör Uydular

| Uydu İsmi | Uplink (Giriş) | Downlink (Çıkış) | Mod |
| :---: | :---: | :---: | :---: |
| **ISS (Space Station)** | 145.990 MHz | 145.800 MHz | FM / APRS |
| **AO-91 (RadFxSat)** | 435.250 MHz | 145.960 MHz | FM |
| **AO-92 (Fox-1B)** | 435.350 MHz | 145.880 MHz | FM |
| **PO-101 (Diwata-2)** | 437.500 MHz | 145.900 MHz | FM |

---

## 🚀 Başarılı Bir Geçiş (Pass) İçin İpuçları

1.  **Açık Görüş Alanı:** Bulunduğunuz yerin gökyüzü görüşü (ufuk çizgisi) açık olmalıdır. Binalar uydunun sinyalini keser.
2.  **Yüksek Açı (Elevation):** Uydunun gökyüzündeki en yüksek noktası ne kadar fazlaysa (80-90 derece), sinyal o kadar güçlüdür.
3.  **Kısa ve Net Mesaj:** Uydu geçişleri sadece birkaç dakika sürer. Çağrı işaretinizi ve bulunduğunuz konumu (Grid Square) söyleyip çıkın. 
    - *Örn: "TA2ABC grid KN40, QSL?"*

---

## 💡 Güvenlik Notu
Uydular çok hassas alıcılara sahiptir. Sinyalinizi uyduya ulaştırmak için 5W (Watt) gibi düşük güçler genellikle yeterlidir. Çok yüksek çıkış güçleri uydunun alıcı devrelerine zarar verebilir.

**73! Uzaydan görüşmek üzere.**
