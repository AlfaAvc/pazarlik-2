# İki Akıllı Ajan Arasında Pazarlık Simülasyonu (`pazarlik-2`)

**Yapay Zekâya Giriş** dersi dönem projesi kapsamında geliştirilen, **Python 3.10+ standart kütüphanesi** ile çalışan kural tabanlı iki ajanlı pazarlık simülasyonu.

- Dış API, ücretli servis, makine öğrenmesi modeli veya grafik arayüz **gerektirmez**.
- Rastgelelik kullanılmaz: aynı girdiler her zaman aynı çıktıyı üretir.
- Tüm kod tek dosyada (`ogrenci_baslangic.py`) ve Türkçe yorumlu olarak hazırlanmıştır.

## Kurallar

| Ajan | Başlangıç Teklifi | Fiyat Sınırı | Her Tur Değişim |
| :--- | :---: | :---: | :---: |
| **Alıcı** (`alici_teklif`) | `60 TL` | En fazla `100 TL` | `+10 TL` (`min()`) |
| **Satıcı** (`satici_teklif`) | `130 TL` | En az `85 TL` | `-10 TL` (`max()`) |

- İki ajan her turda aynı anda birer teklif üretir (tavizler 2. turdan itibaren başlar).
- `alici_fiyati >= satici_fiyati` olduğunda anlaşma sağlanır ve anlaşma fiyatı `(alici_fiyati + satici_fiyati) / 2` olarak hesaplanır.
- Maksimum tur (`5`) bittiğinde hâlâ kesişme yoksa sonuç `anlasma_yok` olur.
- **Fayda (Utility):** Anlaşma varsa alıcı faydası = `alıcı_sınırı - anlaşma_fiyatı`, satıcı faydası = `anlaşma_fiyatı - satıcı_sınırı`; anlaşma yoksa ikisi de `0`.

## Çalıştırma

Ek paket kurulumu gerekmez:

```bash
python3 ogrenci_baslangic.py
python3 ogrenci_baslangic.py --tur 30
```

*(Windows’ta `python3` yerine `python` yazabilirsiniz. `--tur` verilmezse zorunlu 5 tur A/B/C/D testleri ve ek 30 turluk Senaryo C denemesi birlikte çalışır.)*

Açıklamalı ve çıktıları kaydedilmiş Jupyter Notebook sürümü için **`ogrenci_baslangic.ipynb`** dosyasını Jupyter Notebook, JupyterLab veya VS Code ile açabilirsiniz.

## Zorunlu Senaryolar (A, B, C, D)

| Senaryo | Parametrelerde Değişiklik | Beklenen Sonuç |
| :--- | :--- | :--- |
| **A / Standart** | Alıcı: `60/100/+10`, Satıcı: `130/85/-10`, 5 tur | **5. tur, 95.00 TL anlaşma** (Fayda: Alıcı `5 TL`, Satıcı `10 TL`) |
| **B / Uyuşmayan sınırlar** | Alıcı üst sınırı `80`, Satıcı alt sınırı `100` | **Anlaşma yok** |
| **C / Yavaş taviz** | A’daki sınırlar, her iki taviz `2 TL`, 5 tur | **Anlaşma yok** |
| **D / Hızlı taviz** | A’daki sınırlar, her iki taviz `15 TL`, 5 tur | **4. tur, 92.50 TL anlaşma** (Fayda: Alıcı `7.50 TL`, Satıcı `7.50 TL`) |

## Dosya ve Rol Yapısı

| Bölüm | Fonksiyon(lar) | Açıklama |
| :--- | :--- | :--- |
| **1. Kişi — Alıcı Ajan** | `alici_teklif(tur, ajan)` | Alıcının fiyat artışı ve üst sınır (`min`) kontrolü |
| **2. Kişi — Satıcı Ajan** | `satici_teklif(tur, ajan)` | Satıcının fiyat indirimi ve alt sınır (`max`) kontrolü |
| **3. Kişi — Pazarlık Motoru** | `pazarlik(alici, satici, maksimum_tur=5)` | Tur döngüsü, anlaşma kontrolü, geçmiş kaydı ve dönüş sözlüğü |
| **4. Kişi — Test ve Çıktı** | `fayda_hesapla`, `tablo_yazdir`, `tum_senaryolari_test_et` | A/B/C/D senaryoları, fayda hesabı, metin tablosu ve doğrulama |
