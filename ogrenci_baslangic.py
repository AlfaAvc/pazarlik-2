"""YAPAY ZEKÂYA GİRİŞ - DÖNEM PROJESİ
İki Akıllı Ajan Arasında Pazarlık Simülasyonu

Kütüphane kurulumu gerekmiyor. Python 3.10+ yeterlidir.
Aynı girdiler için her zaman aynı çıktılar üretilir (rastgelelik yoktur).

Görev blokları:
- [1. Kişi — Alıcı Ajan]     : alici_teklif()
- [2. Kişi — Satıcı Ajan]    : satici_teklif()
- [3. Kişi — Pazarlık Motoru]: pazarlik()
- [4. Kişi — Test ve Çıktı]  : fayda_hesapla(), tablo_yazdir(), A/B/C/D senaryoları
"""


# =============================================================================
# [1. KİŞİ — ALICI AJAN]
# Her turda ilk teklife "artis" ekler ama "sinir" (üst bütçe) değerini ASLA aşmaz.
# =============================================================================
def alici_teklif(tur, ajan):
    """Alıcının bu turda teklif edeceği fiyatı hesaplar.

    Örnek:
        ajan = {"ilk_teklif": 60, "sinir": 100, "artis": 10}
    """
    # (tur - 1) kullanılır; böylece 1. turda tam olarak ilk_teklif döner.
    hesaplanan = ajan["ilk_teklif"] + (tur - 1) * ajan["artis"]
    # min() sayesinde alıcının teklifi bütçe üst sınırını asla geçemez.
    return min(hesaplanan, ajan["sinir"])


# =============================================================================
# [2. KİŞİ — SATICI AJAN]
# Her turda ilk talepten "indirim" düşer ama "sinir" (alt taban) altına ASLA inmez.
# =============================================================================
def satici_teklif(tur, ajan):
    """Satıcının bu turda isteyeceği fiyatı hesaplar.

    Örnek:
        ajan = {"ilk_teklif": 130, "sinir": 85, "indirim": 10}
    """
    # (tur - 1) kullanılır; böylece 1. turda tam olarak ilk_teklif döner.
    hesaplanan = ajan["ilk_teklif"] - (tur - 1) * ajan["indirim"]
    # max() sayesinde satıcının fiyatı taban alt sınırının altına inemez.
    return max(hesaplanan, ajan["sinir"])


# =============================================================================
# [3. KİŞİ — PAZARLIK MOTORU]
# Her turda iki teklifi aynı anda üretir, kaydeder ve kesişme varsa anlaşır.
# =============================================================================
def pazarlik(alici, satici, maksimum_tur=5):
    """Her tur için iki teklifi hesaplar ve karşılaştırır.

    Anlaşma varsa sözlük döndürür:
      {"durum": "anlasma", "tur": ..., "fiyat": ..., "gecmis": [...]}

    Anlaşma yoksa:
      {"durum": "anlasma_yok", "tur": None, "fiyat": None, "gecmis": [...]}

    Her geçmiş kaydı:
      {"tur": 1, "alici": 60, "satici": 130}
    """
    gecmis = []

    # 1'den maksimum_tur'a kadar (dahil) dönülür.
    for tur in range(1, maksimum_tur + 1):
        # İki ajan aynı turda kendi tekliflerini bağımsız olarak üretir.
        alici_fiyati = alici_teklif(tur, alici)
        satici_fiyati = satici_teklif(tur, satici)

        # Teklifler ekrana yazdırılır ve geçmiş listesine sözlük olarak eklenir.
        print(f"Tur {tur}: Alıcı {alici_fiyati:.2f} TL  |  Satıcı {satici_fiyati:.2f} TL")
        gecmis.append({
            "tur": tur,
            "alici": alici_fiyati,
            "satici": satici_fiyati,
        })

        # Alıcının teklifi satıcının istediği fiyata eşit veya yüksekse anlaşma olur.
        if alici_fiyati >= satici_fiyati:
            anlasma_fiyati = (alici_fiyati + satici_fiyati) / 2
            print(f"ANLAŞMA! Tur: {tur}, Fiyat: {anlasma_fiyati:.2f} TL")
            return {
                "durum": "anlasma",
                "tur": tur,
                "fiyat": anlasma_fiyati,
                "gecmis": gecmis,
            }

    # Tüm turlar bittiği hâlde fiyatlar kesişmediyse anlaşma yok döner.
    print("Anlaşma yok.")
    return {
        "durum": "anlasma_yok",
        "tur": None,
        "fiyat": None,
        "gecmis": gecmis,
    }


# =============================================================================
# [4. KİŞİ — TEST, FAYDA HESABI VE METİN TABLOSU]
# Yönergedeki fayda yorumunu hesaplar, geçmişi tablo olarak gösterir ve
# A, B, C, D zorunlu senaryolarını çalıştırıp doğrular.
# =============================================================================
def fayda_hesapla(alici, satici, sonuc):
    """Basit fayda (utility) hesabı.

    Anlaşma varsa:
      - Alıcı faydası  = alıcı üst sınırı - anlaşma fiyatı
      - Satıcı faydası = anlaşma fiyatı - satıcı alt sınırı
    Anlaşma yoksa iki tarafın faydası da 0 kabul edilir.
    """
    if sonuc["durum"] != "anlasma":
        return 0.0, 0.0
    alici_fayda = alici["sinir"] - sonuc["fiyat"]
    satici_fayda = sonuc["fiyat"] - satici["sinir"]
    return alici_fayda, satici_fayda


def tablo_yazdir(gecmis):
    """Pazarlık geçmişini sade bir metin tablosu olarak yazdırır."""
    print("+-----+--------------+--------------+")
    print("| Tur | Alıcı (TL)   | Satıcı (TL)  |")
    print("+-----+--------------+--------------+")
    for kayit in gecmis:
        print(
            f"| {kayit['tur']:<3} | {kayit['alici']:>12.2f} | {kayit['satici']:>12.2f} |"
        )
    print("+-----+--------------+--------------+")


def senaryo_calistir(ad, alici, satici, maksimum_tur=5):
    """Bir senaryoyu başlık, pazarlık çıktısı, fayda ve özet tablo ile çalıştırır."""
    print("\n" + "=" * 56)
    print(f"Senaryo {ad}")
    print(
        f"Alıcı : ilk={alici['ilk_teklif']}, sınır={alici['sinir']}, artış=+{alici['artis']} TL"
    )
    print(
        f"Satıcı: ilk={satici['ilk_teklif']}, sınır={satici['sinir']}, indirim=-{satici['indirim']} TL | Maks. tur: {maksimum_tur}"
    )
    print("-" * 56)

    sonuc = pazarlik(alici, satici, maksimum_tur=maksimum_tur)
    alici_fayda, satici_fayda = fayda_hesapla(alici, satici, sonuc)

    print(f"Fayda -> Alıcı: {alici_fayda:.2f} TL | Satıcı: {satici_fayda:.2f} TL")
    tablo_yazdir(sonuc["gecmis"])
    print("Sonuç:", sonuc)
    return sonuc


def tum_senaryolari_test_et():
    """Yönergedeki A, B, C ve D senaryoları ile sınır kurallarını doğrular."""
    senaryo_a = senaryo_calistir(
        "A / Standart",
        {"ilk_teklif": 60, "sinir": 100, "artis": 10},
        {"ilk_teklif": 130, "sinir": 85, "indirim": 10},
        maksimum_tur=5,
    )
    assert senaryo_a["durum"] == "anlasma" and senaryo_a["tur"] == 5 and senaryo_a["fiyat"] == 95.0

    senaryo_b = senaryo_calistir(
        "B / Uyuşmayan Sınırlar",
        {"ilk_teklif": 60, "sinir": 80, "artis": 10},
        {"ilk_teklif": 130, "sinir": 100, "indirim": 10},
        maksimum_tur=5,
    )
    assert senaryo_b["durum"] == "anlasma_yok" and senaryo_b["tur"] is None and senaryo_b["fiyat"] is None

    senaryo_c = senaryo_calistir(
        "C / Yavaş Taviz",
        {"ilk_teklif": 60, "sinir": 100, "artis": 2},
        {"ilk_teklif": 130, "sinir": 85, "indirim": 2},
        maksimum_tur=5,
    )
    assert senaryo_c["durum"] == "anlasma_yok" and senaryo_c["tur"] is None and senaryo_c["fiyat"] is None

    senaryo_d = senaryo_calistir(
        "D / Hızlı Taviz",
        {"ilk_teklif": 60, "sinir": 100, "artis": 15},
        {"ilk_teklif": 130, "sinir": 85, "indirim": 15},
        maksimum_tur=5,
    )
    assert senaryo_d["durum"] == "anlasma" and senaryo_d["tur"] == 4 and senaryo_d["fiyat"] == 92.5

    # Sınır kontrolleri: teklifler hiçbir turda kendi sınırını aşmamalıdır.
    alici_ornek = {"ilk_teklif": 60, "sinir": 100, "artis": 10}
    satici_ornek = {"ilk_teklif": 130, "sinir": 85, "indirim": 10}
    assert alici_teklif(1, alici_ornek) == 60
    assert satici_teklif(1, satici_ornek) == 130
    assert alici_teklif(10, alici_ornek) == 100
    assert satici_teklif(10, satici_ornek) == 85

    print("\n" + "=" * 56)
    print("Doğrulama: A, B, C, D senaryoları ve sınır testleri GEÇTİ.")


def ek_30_tur_denemesi():
    """Ek deneme: Senaryo C (yavaş taviz) 30 tur çalıştırılırsa 19. turda anlaşır."""
    senaryo_c_30 = senaryo_calistir(
        "C / Yavaş Taviz — Ek 30 Tur Denemesi",
        {"ilk_teklif": 60, "sinir": 100, "artis": 2},
        {"ilk_teklif": 130, "sinir": 85, "indirim": 2},
        maksimum_tur=30,
    )
    assert senaryo_c_30["durum"] == "anlasma" and senaryo_c_30["tur"] == 19 and senaryo_c_30["fiyat"] == 95.0
    print("\nEk doğrulama: Senaryo C 30 turda 19. tur ve 95.00 TL ile anlaşma sağladı (GEÇTİ).")


def ozel_tur_calistir(maksimum_tur):
    """Dört zorunlu senaryoyu (A, B, C, D) belirtilen maksimum tur ile çalıştırır."""
    senaryolar = [
        ("A / Standart", {"ilk_teklif": 60, "sinir": 100, "artis": 10}, {"ilk_teklif": 130, "sinir": 85, "indirim": 10}),
        ("B / Uyuşmayan Sınırlar", {"ilk_teklif": 60, "sinir": 80, "artis": 10}, {"ilk_teklif": 130, "sinir": 100, "indirim": 10}),
        ("C / Yavaş Taviz", {"ilk_teklif": 60, "sinir": 100, "artis": 2}, {"ilk_teklif": 130, "sinir": 85, "indirim": 2}),
        ("D / Hızlı Taviz", {"ilk_teklif": 60, "sinir": 100, "artis": 15}, {"ilk_teklif": 130, "sinir": 85, "indirim": 15}),
    ]
    for ad, alici, satici in senaryolar:
        senaryo_calistir(ad, alici, satici, maksimum_tur=maksimum_tur)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="İki akıllı ajan arasında kural tabanlı pazarlık simülasyonu."
    )
    parser.add_argument(
        "--tur",
        type=int,
        default=None,
        help="Özel maksimum tur sayısı (ör. --tur 30). Boş bırakılırsa zorunlu 5 tur testleri + ek 30 tur C denemesi çalışır.",
    )
    args = parser.parse_args()

    if args.tur is not None:
        if args.tur < 1:
            parser.error("--tur en az 1 olmalıdır.")
        ozel_tur_calistir(args.tur)
    else:
        tum_senaryolari_test_et()
        ek_30_tur_denemesi()

