# 🌀 Toroid ve Balun Rehberi (Materyal Mühendisliği)

Amatör telsizcilikte anten sistemlerinin (Antenna Match) kalbi toroid çekirdeklerdir. Doğru materyali seçmek, verimliliği %20-40 arasında artırabilir.

---

## 🎨 1. Materyal Bilimi: Renk Kodları

Toroidler "Demir Tozu" ve "Ferrit" olmak üzere iki ana kategoriye ayrılır.

### Demir Tozu Toroidler (T-Series) - Rezonal Devreler
Düşük kayıp ve yüksek stabilite gerektiren devrelerde kullanılır.
- **Kırmızı (Mix 2):** 0.5 - 30 MHz. HF için en popülerdir.
- **Sarı (Mix 6):** 2 - 50 MHz. Yüksek frekans VHF sınırına yakın HF için.
- **Siyah (Mix 10):** 10 - 90 MHz. VHF ve 6 metre bandı.

### Ferrit Toroidler (FT-Series) - Geniş Bantlı Balunlar
Yüksek geçirgenlik (Permeability) gerektiren unun ve balun uygulamalarında kullanılır.
- **Mix 43 (Siyah/Gri):** 1 - 50 MHz. EFHW (End Fed) antenlerin 49:1 transformatörleri için altın standarttır.
- **Mix 31:** EMI/RFI filtreleme için en ideali.

---

## 📐 2. Indüktans ($L$) ve Sarım Sayısı ($N$)

Bir toroidin hedeflenen indüktansa ($uH$) ulaşması için gereken sarım sayısı formülü:

$$N = 100 \times \sqrt{\frac{L_{uH}}{A_L}}$$

- $N$: Sarım Sayısı (Her geçiş bir sarım sayılır).
- $A_L$: Toroid veri sayfasındaki katsayı.
- $L$: Hedeflenen mikrohenry değeri.

---

## 🛠️ 3. Balun ve Unun Tipleri

- **1:1 Balun (Current Balun):** Anten ile koaksiyel kabloyu izole eder, kablo üzerinden RF sızmasını (Common Mode) engeller.
- **4:1 Balun:** Dipol antenin yüksek empedanslı uçlarını 50 Ohm koaksiyel hatta uydurmak için.
- **9:1 Unun:** Uzun tel (Long Wire) antenlerin 450 Ohm civarındaki empedansını 50 Ohm'a düşürmek için.

---

## 💡 Profesyonel İpuçları
1.  **Sarım Kalitesi:** Sargılar çekirdeğin yüzeyine sıkıca ama tel yalıtımını bozmadan (Teflon bant kullanımı önerilir) sarılmalıdır.
2.  **Sıcaklık:** Eğer toroidiniz yayın sırasında ısınıyorsa, materyal doyuma (saturation) ulaşmış veya yanlış Mix seçilmiştir. Bu güç kaybıdır.
3.  **Bifilar Sarım:** Telin her iki ucunun birbirine bükülerek (twisted pair) sarılması, yüksek empedanslı transformatörlerde faz farkını azaltır.

**73! Mükemmel empedans uyumu ve ferrah sinyaller dileriz.**
