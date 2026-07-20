"""
Kitap Takip Uygulaması
Amaç: Okunan/okunacak kitapları ekleyen, listeleyen, durumunu (okundu/okunmadı) 
güncelleyen ve silen basit bir konsol uygulaması. Kitaplar 'kitaplar.json' 
dosyasında saklanır; program kapanıp açılınca kayıtlar korunur.

Nasıl Çalıştırılır:
python3 kitap.py

İşlevler:
1. Kitapları Listele
2. Yeni Kitap Ekle (boş başlık/yazar kabul etmez)
3. Okundu/Okunmadı İşaretle
4. Kitap Sil
5. Kitap Ara (Gelişmiş Bonus Özellik)
6. Çıkış (kayıtları dosyaya yazar)
"""

import json

# Tüm kitapları içinde tutacağımız ana liste (liste içinde sözlük yapısı)
kitaplar = []
dosya_yolu = "kitaplar.json"

def kitaplari_yukle():
    """Program başlarken hocanın anlattığı try-except yöntemiyle dosyayı okur."""
    global kitaplar
    try:
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            kitaplar = json.load(dosya)
        print("Kitaplar başarıyla yüklendi.\n")
    except FileNotFoundError:
        # Hoca derste anlattıysa: Dosya henüz yoksa program çökmez, buraya düşer.
        kitaplar = []
        print("Kitap Takip Uygulamasına Hoş Geldiniz!")
        print("Kayıt dosyası bulunamadı. Yeni bir liste oluşturuldu.\n")
    except Exception:
        # Diğer beklenmedik hatalar için koruma
        kitaplar = []
        print("Kayıt dosyası okunurken hata oluştu. Boş liste oluşturuldu.\n")

def kitaplari_kaydet():
    """Yapılan her değişiklikten sonra güncel listeyi dosyaya yazar."""
    try:
        with open(dosya_yolu, "w", encoding="utf-8") as dosya:
            # ensure_ascii=False Türkçe karakterlerin bozulmasını engeller
            json.dump(kitaplar, dosya, ensure_ascii=False, indent=4)
        print("Kitaplar başarıyla kaydedildi.")
    except Exception:
        print("Hata: Değişiklikler dosyaya kaydedilemedi!")

def kitaplari_listele():
    """Mevcut kitapları numaralandırılmış olarak ekrana basar."""
    if not kitaplar:
        print("Henüz kayıtlı kitap yok.\n")
        return

    print("--- KİTAP LİSTESİ ---")
    for sira, kitap in enumerate(kitaplar, 1):
        durum = "okundu" if kitap["okundu_mu"] else "okunmadı"
        print(f"{sira}. {kitap['baslik']} - {kitap['yazar']} [{durum}]")
    print("---------------------\n")

def kitap_ekle():
    """Yeni kitap ekleme işlevi."""
    baslik = input("Kitap başlığı: ").strip()
    yazar = input("Yazar: ").strip()

    # Boş giriş kontrolü (Yönerge gereği zorunlu) [cite: 4, 227]
    if not baslik or not yazar:
        print("Hata: Başlık veya yazar alanı boş bırakılamaz!\n")
        return

    yeni_kitap = {
        "baslik": baslik,
        "yazar": yazar,
        "okundu_mu": False  # Varsayılan olarak okunmadı başlar
    }
    
    kitaplar.append(yeni_kitap)
    print(f"'{baslik}' başarıyla eklendi.")
    kitaplari_kaydet()
    print()

def durum_degistir():
    """Kitabın okundu/okunmadı durumunu günceller."""
    if not kitaplar:
        print("Güncellenecek kitap yok.\n")
        return

    kitaplari_listele()
    
    try:
        secim = input("Durumunu değiştirmek istediğiniz kitabın numarası: ")
        sira = int(secim)  # Harf girilirse ValueError fırlatır ve çökmeyi engeller [cite: 217, 231]
        
        if 1 <= sira <= len(kitaplar):
            kitap = kitaplar[sira - 1]
            # Durumu tersine çevir (True ise False, False ise True yapar)
            kitap["okundu_mu"] = not kitap["okundu_mu"]
            
            yeni_durum = "okundu" if kitap["okundu_mu"] else "okunmadı"
            print(f"'{kitap['baslik']}' artık [{yeni_durum}] olarak işaretlendi.")
            kitaplari_kaydet()
            print()
        else:
            print("Geçersiz kitap numarası!\n")
            
    except ValueError:
        print("Hata: Lütfen geçerli bir sayı girin!\n")

def kitap_sil():
    """Listeden kitap siler."""
    if not kitaplar:
        print("Silinecek kitap yok.\n")
        return

    kitaplari_listele()
    
    try:
        secim = input("Silmek istediğiniz kitabın numarası: ")
        sira = int(secim)
        
        if 1 <= sira <= len(kitaplar):
            silinen = kitaplar.pop(sira - 1)
            print(f"'{silinen['baslik']}' başarıyla silindi.")
            kitaplari_kaydet()
            print()
        else:
            print("Geçersiz kitap numarası!\n")
            
    except ValueError:
        print("Hata: Lütfen geçerli bir sayı girin!\n")

def kitap_ara():
    """Kitap adı veya yazar adına göre arama yapar (Ek Özellik)."""
    if not kitaplar:
        print("Kütüphane boş, arama yapılamaz.\n")
        return

    arama_terimi = input("Aramak istediğiniz kitap adı veya yazar: ").strip().lower()
    if not arama_terimi:
        print("Hata: Boş arama yapılamaz!\n")
        return

    bulunanlar = []
    for sira, kitap in enumerate(kitaplar, 1):
        # Küçük/büyük harf duyarlılığını ortadan kaldırarak arama yapıyoruz
        if arama_terimi in kitap["baslik"].lower() or arama_terimi in kitap["yazar"].lower():
            bulunanlar.append((sira, kitap))

    if bulunanlar:
        print(f"\n--- '{arama_terimi}' İçin Arama Sonuçları ---")
        for sira, kitap in bulunanlar:
            durum = "okundu" if kitap["okundu_mu"] else "okunmadı"
            print(f"{sira}. {kitap['baslik']} - {kitap['yazar']} [{durum}]")
        print("-----------------------------------------\n")
    else:
        print(f"'{arama_terimi}' ile eşleşen bir kitap bulunamadı.\n")

def ana_menu():
    """Uygulamanın ana döngüsünü çalıştırır."""
    kitaplari_yukle()
    
    while True:
        print("KİTAP TAKİP UYGULAMASI")
        print("1. Kitapları Listele")
        print("2. Yeni Kitap Ekle")
        print("3. Okundu/Okunmadı İşaretle")
        print("4. Kitap Sil")
        print("5. Kitap Ara")
        print("6. Çıkış")
        
        secim = input("Seçiminiz (1-6): ").strip()
        print()
        
        if secim == "1":
            kitaplari_listele()
        elif secim == "2":
            kitap_ekle()
        elif secim == "3":
            durum_degistir()
        elif secim == "4":
            kitap_sil()
        elif secim == "5":
            kitap_ara()
        elif secim == "6":
            print("Programdan çıkılıyor... İyi günler!")
            break
        else:
            print("Geçersiz seçim! Lütfen 1-6 arası bir değer girin.\n")

# Programın tetiklendiği ana giriş noktası
if __name__ == "__main__":
    ana_menu()