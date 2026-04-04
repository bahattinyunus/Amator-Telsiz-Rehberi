# 💻 Telsiz Programlama ve CHIRP Rehberi

El telsizlerini (Baofeng, Yaesu, Quansheng vb.) manuel olarak tuş takımıyla programlamak zaman alıcı ve hata yapmaya müsaittir. **CHIRP**, bu süreci bilgisayar üzerinden yönetmenizi sağlayan en popüler açık kaynaklı yazılımdır.

---

## 🛠️ Gerekli Ekipmanlar

1.  **Programlama Kablosu:** Telsizinizin markasına uygun (Genellikle 2-pin Kenwood tipi) USB programlama kablosu.
2.  **CHIRP Yazılımı:** [chirp.danplanet.com](https://chirp.danplanet.com) üzerinden en son sürümü indirin.
3.  **Sürücüler (Drivers):** Kablonun bilgisayarınızda bir "COM Port" olarak görünmesi için gerekli USB-to-Serial sürücüleri (Proshific veya CH340).

---

## 📝 Adım Adım Programlama

### 1. Yedekleme (Backup)
Telsizde herhangi bir değişiklik yapmadan önce mutlaka mevcut ayarları bilgisayarınıza çekin:
- Telsizi kapatın ve kabloyu bağlayın.
- CHIRP içinde **Radio -> Download From Radio** seçeneğini kullanın.
- Bu dosyayı `.img` formatında güvenli bir yere kaydedin.

### 2. Frekans Ekleme
Açılan listede şu sütunları doldurun:
- **Frequency:** Röle çıkış veya simpleks frekansı (Örn: 145.600).
- **Tone Mode:** `Tone` (Sadece göndermede ton) veya `TSQL` (Hem gönderme hem dinlemede ton).
- **Tone:** Rölenin istediği ton (Örn: 88.5).
- **Duplex:** Röle için `-` veya `+` (VHF röleler için genelde `-`).
- **Offset:** Frekans kayması (VHF için `0.600`, UHF için `5.000` veya `7.600`).

### 3. Telsize Yükleme
- Ayarlarınızı bitirdikten sonra **Radio -> Upload To Radio** seçeneğini kullanın.
- İşlem bitene kadar telsizi kapatmayın veya kabloyu çekmeyin.

---

## 💡 İpuçları ve Hata Giderme

- **Kablo Hatası:** Eğer CHIRP telsizi görmüyorsa, kablonun telsize **tam olarak** oturduğundan emin olun (Bazen çok sert bastırmak gerekebilir).
- **Sürücü Uyumsuzluğu:** Özellikle klon kablolarda eski sürüm sürücüler gerekebilir.
- **CHIRP-Next:** Yeni nesil telsizler (Quansheng UV-K5 vb.) için "CHIRP-Next" sürümünü kullanmanız önerilir.

---

## 📡 CSV Aktarımı
Eğer çok fazla frekansınız varsa, bunları Excel'de düzenleyip CHIRP'e `.csv` olarak aktarabilirsiniz. Bu, onlarca röleyi saniyeler içinde telsize yüklemenizi sağlar.

**73! Dijital programlama dünyasında başarılar.**
