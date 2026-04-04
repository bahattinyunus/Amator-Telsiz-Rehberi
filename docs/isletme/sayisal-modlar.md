# 🌐 Sayısal Modlar ve Dijital Haberleşme (DMR, C4FM, EchoLink)

Geleneksel analog haberleşmenin (FM/AM) aksine, dijital modlar sesin veriye (data) dönüştürülüp iletilmesini sağlar. Bu sayede parazitsiz, kristal netliğinde ve internet entegrasyonlu haberleşme imkanı doğar.

---

## 📻 1. DMR (Digital Mobile Radio) Nedir?

DMR, amatör telsizcilikte en yaygın dijital protokoldür. Bir frekansta **iki eşzamanlı görüşme** (Timeslot 1 ve 2) yapmanıza olanak tanır.

### Temel DMR Kavramları
1.  **DMR ID:** Her amatör telsizcinin internet şebekesinde tanınması için [RadioID.net](https://radioid.net) üzerinden aldığı benzersiz numara.
2.  **TalkGroup (TG):** Belirli bir konu veya bölge için oluşturulmuş dijital gruplar (Örn: TG 286 - Tüm Türkiye).
3.  **Color Code:** Dijital rölelerin birbirini tanıması için kullanılan "ton" benzeri bir güvenlik kodu.
4.  **Timeslot (TS):** Frekansın ikiye bölündüğü zaman dilimleri (Genellikle TS1 dünya çapında, TS2 yerel görüşmeler içindir).

---

## 💫 2. C4FM ve D-Star

- **C4FM (System Fusion):** Yaesu tarafından geliştirilen, kullanımı çok kolay ve sezgisel bir dijital moddur. Cihazlar analog ve dijital modlar arasında otomatik geçiş (AMS) yapabilir.
- **D-Star:** Icom tarafından geliştirilen ilk amatör dijital protokolüdür. Geniş bir ağ altyapısına sahiptir.

---

## 🖼️ 3. SSTV (Slow Scan TV): Radyo ile Görüntü Gönderimi

SSTV, bilgisayarınızdaki bir görüntünün radyo frekansları üzerinden ses olarak (melodik bir cızırtı şeklinde) gönderilip başka bir amatör tarafından çözülmesidir.

- **MMSSTV:** Windows için en popüler ücretsiz yazılım.
- **Robot36:** Android cihazlarla el telsizi hoparlöründen dinleyerek resim çözmek için ideal uygulama.
- **Kullanım:** Telsizinizin hoparlörünü bilgisayarın mikrofonuna, mikrofonu ise hoparlörüne (veya kabloyla) bağlayın ve "Auto" modunda dinleyin.
- **Frekans:** Türkiye ve Region 1'de 144.500 MHz (VHF) ve 433.400 MHz (UHF) civarında SSTV trafikleri görülebilir.

---

## 💻 4. FT8/FT4: Zayıf Sinyal Modları

Bilgisayarın işlem gücüyle, insan kulağının duyamadığı çok zayıf sinyalleri (-24 dB seviyelerine kadar) çözebilen modlardır.

- **WSJT-X:** Bu modların ana yazılımıdır.
- **Zaman Senkronizasyonu:** FT8'de bilgisayar saatinin 1 saniyeden daha az hata payıyla senkronize olması şarttır (**Meinberg NTP** veya **Dimension 4** önerilir).
- **Haberleşme:** Suna sadece "Çağrı İşareti", "Rapor" ve "Grid Square (Konum)" bilgileri otomatik olarak değiş-tokuş edilir.

---

## 📡 5. Sayısal Konum Bildirimi (APRS)

**APRS (Automatic Packet Reporting System)**, telsizinizden GPS konumunuzun, hava durumu verilerinizin veya kısa mesajlarınızın havadan paket veri şeklinde gönderilmesidir.
- **Frekans:** Türkiye'de 144.800 MHz tüm Türkiye genelinde standart APRS kanalıdır.
- **Kullanım:** İnternet üzerinden [aprs.fi](https://aprs.fi) adresinden hareket halindeki amatör telsizcileri takip edebilirsiniz.

---

## 💡 Sayısal Modlara Geçiş İpucu
Dijital sistemlere girmek için önce bir **DMR ID** almalısınız. Ardından "Hotspot" adı verilen küçük internet-gateway cihazları kullanarak evinizden dünyaya açılabilirsiniz.

**73! Dijital dünyada görüşmek üzere.**
