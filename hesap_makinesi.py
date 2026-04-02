def hesap_makinesi():
    print("--- Python Gelişmiş Hesap Makinesi ---")
    print("İşlemler: + , - , * , /")

    try:
        sayi1 = float(input("Birinci sayıyı giriniz: "))
        islem = input("Yapılacak işlemi seçiniz (+, -, *, /): ")
        sayi2 = float(input("İkinci sayıyı giriniz: "))

        if islem == "+":
            sonuc = sayi1 + sayi2
        elif islem == "-":
            sonuc = sayi1 - sayi2
        elif islem == "*":
            sonuc = sayi1 * sayi2
        elif islem == "/":
            if sayi2 == 0:
                print("Hata: Bir sayı sıfıra bölünemez!")
                return
            sonuc = sayi1 / sayi2
        else:
            print("Geçersiz işlem karakteri!")
            return

        print(f"İşlem Sonucu: {sayi1} {islem} {sayi2} = {sonuc}")

    except ValueError:
        print("Hata: Lütfen sadece sayısal değerler giriniz!")

# Programı çalıştır
if __name__ == "__main__":
    hesap_makinesi()
