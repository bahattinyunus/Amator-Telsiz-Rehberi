# 🎙️ İzole Dijital Ses Arayüzü (Easy-Digi) Yapımı

Bilgisayarınızı (PC) amatör telsizinize doğrudan bağlamak, gürültüye (Ground Loop) ve hatta telsizinizin veya ses kartınızın yanmasına neden olabilir. **İzole bir ses arayüzü**, bu iki cihaz arasındaki elektriksel bağı fiziksel olarak keser (optik veya trafo ile).

---

## 🛠️ Devre Şeması ve Parçalar

### Gerekli Malzemeler
1.  **İki Adet 600:600 Ohm İzolasyon Trafosu:** Genellikle küçük kırmızı trafolardır. Ses sinyalini manyetik alanla aktarır.
2.  **İç ve Dış Kablolar:** 3.5mm Stereo jacklar (PC için) ve telsizinize uygun jack/konnektör.
3.  **İsteğe Bağlı:** Kutu, 10k Potansiyometre (Ses seviyesi ayarı için).

---

## 📻 Bağlantı Mantığı (Pinout)

Devre iki ana kısımdan oluşur: **TX (Gönderme)** ve **RX (Alma)**.

### RX (Telsizden -> Bilgisayara)
- Telsizin hoparlör çıkışını (SPK) izolasyon trafosunun girişine bağlayın.
- Trafonun çıkışını bilgisayarın MIC (Mikrofon) girişine bağlayın.
- *Sonuç:* Telsizden gelen sese radyo amatörü müdahale etmeden PC'ye aktarılır.

### TX (Bilgisayardan -> Telsize)
- Bilgisayarın SPK (Hoparlör) çıkışını ikinci izolasyon trafosunun girişine bağlayın.
- Trafonun çıkışını telsizin MIC (Mikrofon) girişine bağlayın.
- *Sonuç:* Bilgisayarın ürettiği (SSTV/FT8 vb.) ses telsiz üzerinden havaya yayılır.

---

## ⚡ PTT Kontrolü (VOX)

Bu basit devrede telsizinizin göndermeye geçmesi (PTT) için iki yöntem vardır:
1.  **VOX:** Telsizinizin VOX (Sesi duyduğunda göndermeye geç) özelliğini açın. En basit yöntemdir.
2.  **Opto-İzolatör (İleri Seviye):** Bilgisayarın seri portundan (veya USB-Serial dönüştürücüden) gelen sinyali telsizin PTT bacağına bağlamak için bir 4N25 opto-izolatör devresi eklenebilir.

---

## 💡 Dikkat Edilmesi Gerekenler
- **Ses Seviyesi:** Bilgisayarın sesini asla %100 yapmayın. Telsizin girişini aşırı yüklemek (Overdrive) sinyalin bozulmasına ve başkaları tarafından çözülememesine neden olur. %30-50 arası idealdir.
- **ALC Ayarı:** Telsiz üzerindeki ALC (Otomatik Seviye Kontrolü) göstergesini takip edin, minimum seviyede tutun.

**73! Kendi yaptığınız arayüzle dijital dünyada görüşmek üzere.**
