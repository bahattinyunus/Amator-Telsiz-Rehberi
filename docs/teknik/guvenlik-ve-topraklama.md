# ⚠️ Güvenlik, Topraklama ve İnsan Sağlığı

Amatör telsizcilik sadece bir hobi değil, aynı zamanda yüksek gerilim (AC) ve radyo frekans enerjisi (RF) ile uğraşılan teknik bir faaliyettir. **Güvenlik, sinyalden daha önemlidir.**

---

## ⚡ 1. Elektriksel Güvenlik

Telsiz istasyonunuzdaki cihazların metal gövdeleri, bir kaçak durumunda sizi çarpabilir.

- **Şasi Topraklaması:** Güç kaynağı (PSU) ve telsizin arkasındaki topraklama vidalarını (GND) kalın bir bakır telle birbirine ve prizin toprak hattına bağlayın.
- **Sigorta (Fuse):** Besleme hattına hem artı (+) hem de eksi (-) kutuplara uygun değerde sigorta takın.
- **Şalter:** İstasyonunuzun ana girişine acil durumlarda tüm elektriği kesecek bir şalter yerleştirin.

---

## 📡 2. RF Topraklaması (GND)

Radyo dalgaları, telsizin şasisi üzerinden size "ısı" veya "karıncalanma" (RF Bite) olarak geri dönebilir.

- **Amaç:** Antendeki dengesiz akımları toprağa iletmek ve paraziti (QRM) azaltmak.
- **Uygulama:** Mümkünse telsiz odasından dışarıya, toprağa çakılmış bir bakır kazığa (Rod) en kısa yoldan bağlantı yapın.
- **Dikkat:** Uzun topraklama kabloları yüksek frekanslarda bir "anten" gibi davranabilir. Kablo boyunu çeyrek dalga boyunun tam katlarından uzak tutun.

---

## ⛈️ 3. Yıldırım Koruması

Yıldırımın doğrudan antene düşmesi nadirdir, ancak yakınlara düşen bir yıldırımın indüklediği statik elektrik cihazlarınızı yakabilir.

- **Lightning Arrester:** Anten kablosunun binaya girdiği yere bir yıldırım tutucu (Surge Protector) takın.
- **Ayırma:** Gökyüzü karardığında ve fırtına başladığında **anten kablosunu telsizden fiziksel olarak ayırın** ve cihazdan uzak bir yere bırakın. En güvenli yöntem budur.

---

## ☢️ 4. RF Maruziyeti ve İnsan Sağlığı

Yüksek güçlerde (QRO) yapılan yayınlar, vücut dokularında ısınmaya neden olabilir.

- **Güvenli Mesafe:** Antenlerinizi insanların oturduğu veya balkon gibi sık kullanılan alanlardan mümkün olduğunca uzağa ve yükseğe kurun.
- **Yüksek Güç:** 50W ve üzeri güçlerde, antene 2 metreden daha yakın durulmamalıdır (Frekansa göre değişir).
- **Yasal Limitler:** BTK ve IARU tarafından belirlenen RF maruziyet limitlerine uyun.

---

## 💡 Güvenlik Kontrol Listesi (Checklist)

1.  [ ] Tüm cihaz şasileri toprağa bağlı mı?
2.  [ ] Besleme kablolarında sigorta var mı?
3.  [ ] Kablolarda ferrit nüve (parazit engelleyici) kullanılıyor mu?
4.  [ ] Anten binanın paratonerine çok yakın mı?
5.  [ ] Telsiz başında yangın tüpü bulunduruyor musunuz?

**73! Önce emniyet, sonra samimiyet.**
