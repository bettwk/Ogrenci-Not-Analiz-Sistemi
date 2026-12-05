import numpy as np
class Ogrenci:
    def __init__(self, ad, numara):
        self.ad=ad
        self.numara=str(numara).strip()
        self.notlar=[]

    def not_ekle(self, notlar):
        if 0<=notlar<=100:
            self.notlar.append(notlar)
        else:
            print("gecersiz not! 0-100 arasinda giriniz")

    def ortalama_hesapla(self):
        not_listesi=np.array(self.notlar)
        if len(not_listesi)>0:
            return np.mean(not_listesi)
        return None

    def gecti_mi(self):
        ort = self.ortalama_hesapla()
        if ort is None:
            return "Not bulunmuyor"
        if ort>=50:
            return "Gecti!"
        return "Kaldi"

class Sinif:
    def __init__(self):
        self.ogrenciler=[]

    def ogrenci_bul(self, numara):
        numara = str(numara).strip()
        for ogrenci in self.ogrenciler:
            if ogrenci.numara == numara:
                return ogrenci
        return None

    def ogrenci_ekle(self, ogrenci):
        if self.ogrenci_bul(ogrenci.numara) is not None:
            print("Bu numarada bir ogrenci zaten kayitli!")
            return False
        self.ogrenciler.append(ogrenci)
        return True

    def istatistikler(self):
        ortalamalar = []
        for ogrenci in self.ogrenciler:
            ort = ogrenci.ortalama_hesapla()
            if ort is not None:
                ortalamalar.append(ort)
        if len(ortalamalar) == 0:
            return None
        ortalama_dizisi = np.array(ortalamalar)
        return {
            "sinif_ortalamasi": np.mean(ortalama_dizisi),
            "en_yuksek": np.max(ortalama_dizisi),
            "en_dusuk": np.min(ortalama_dizisi),
            "standart_sapma": np.std(ortalama_dizisi),
        }

sinif = Sinif()

o1=Ogrenci("beto", "24290266")
o1.not_ekle(30)
o1.not_ekle(90)
sinif.ogrenci_ekle(o1)
print(o1.notlar)
print(o1.ortalama_hesapla())

while True:
    print("\n---MENU---")
    print("1. Ogrenci Ekle")
    print("2. Not Gir")
    print("3. Ogrencileri Goruntule")
    print("4. Sinif Analizi")
    print("5. Cikis")

    secim = input("Seciminiz:").strip()
    if secim == "1":
        ad=input("Ogrenci adini giriniz: ").strip()
        numara=input("Ogrenci numarasini giriniz: ").strip()
        o2=Ogrenci(ad, numara)
        if sinif.ogrenci_ekle(o2):
            print("Ogrenci eklendi.")

    elif secim == "2":
        numara=input("Not girilecek ogrencinin numarasini giriniz:")
        bulunan = sinif.ogrenci_bul(numara)

        if bulunan is None:
            print("Bu numarada öğrenci bulunamadi")
        else:
            try:
                yeni_not = float(input("Not: "))
            except ValueError:
                print("Gecersiz giris! Lutfen sayisal bir not giriniz.")
            else:
                bulunan.not_ekle(yeni_not)

    elif secim == "3":
        if len(sinif.ogrenciler) == 0:
            print("Sinifta henuz ogrenci yok")
        else:
            for ogrenci in sinif.ogrenciler:
                ort= ogrenci.ortalama_hesapla()
                if ort is None:
                    ort_yazi="Not yok"
                else:
                    ort_yazi=round(float(ort),2)

                print(ogrenci.numara, "-", ogrenci.ad,
                      "| Notlar:", ogrenci.notlar,
                      "| Ortalama:", ort_yazi,
                      "| Durum:", ogrenci.gecti_mi())

    elif secim == "4":
        sonuc = sinif.istatistikler()
        if sonuc is None:
            print("Analiz için yeterli not yok.")
        else:
            print("Sınıf ortalaması:", round(float(sonuc["sinif_ortalamasi"]), 2))
            print("En yüksek ortalama:", round(float(sonuc["en_yuksek"]), 2))
            print("En düşük ortalama:", round(float(sonuc["en_dusuk"]), 2))
            print("Standart sapma:", round(float(sonuc["standart_sapma"]), 2))

    elif secim == "5":
        print("Cikiliyor...")
        break

    else:
        print("Gecersiz secim, 1-5 arasinda bir sayi girin.")
