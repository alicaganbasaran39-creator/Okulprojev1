import json
import os

DOSYA = "kayitlar.json"

def kayitlari_yukle():
    if os.path.exists(DOSYA):
        with open(DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def kayitlari_kaydet(kayitlar):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(kayitlar, f, ensure_ascii=False, indent=2)

kayitlar = kayitlari_yukle()

while True:
    islem = input("Ne yapmak istersiniz? (kayit/islem/cikis): ").strip().lower()

    if islem == "kayit":
        tc = input("TC numarası girin: ")
        ad = input("Adınızı girin: ")
        annead = input("Anne adı girin: ")
        babaad = input("Baba adı girin: ")
        okulnum = input("Okul numarası girin: ")

        kayit = {
            "tc": tc,
            "ad": ad,
            "annead": annead,
            "babaad": babaad,
            "okulnum": okulnum
        }
        kayitlar.append(kayit)
        kayitlari_kaydet(kayitlar)
        print("✅ Kayıt başarıyla kaydedildi!\n")

    elif islem == "islem":
        adminkod = input("Admin kodu girin: ")
        if adminkod == "1234":
            if len(kayitlar) == 0:
                print("⚠️ Henüz kayıt bulunmuyor.\n")
            else:
                print("\n--- TÜM KAYITLAR ---")
                for i, k in enumerate(kayitlar, 1):
                    print(f"{i}. TC: {k['tc']} | Ad: {k['ad']} | Anne: {k['annead']} | Baba: {k['babaad']} | Okul No: {k['okulnum']}")
                print("--------------------\n")
        else:
            print("❌ Yanlış admin kodu!\n")

    elif islem == "cikis":
        print("Program kapatılıyor...")
        break

    else:
        print("⚠️ Geçersiz seçenek!\n")
