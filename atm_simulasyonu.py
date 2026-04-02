def atm_merkezi():
    bakiye = 5000  # Başlangıç bakiyesi
    pin = "1234"
    deneme_hakki = 3

    print("--- BAYKAR Bank ATM Sistemine Hoş Geldiniz ---")

    while deneme_hakki > 0:
        girilen_pin = input("Lütfen 4 haneli PIN kodunuzu giriniz: ")
        if girilen_pin == pin:
            print("\nGiriş Başarılı!\n")
            while True:
                print("1- Bakiye Sorgula\n2- Para Yatır\n3- Para Çek\n4- Çıkış")
                secim = input("Yapmak istediğiniz işlemi seçin: ")

                if secim == "1":
                    print(f"Güncel Bakiyeniz: {bakiye} TL")
                elif secim == "2":
                    miktar = float(input("Yatırmak istediğiniz tutar: "))
                    bakiye += miktar
                    print(f"Yeni Bakiyeniz: {bakiye} TL")
                elif secim == "3":
                    miktar = float(input("Çekmek istediğiniz tutar: "))
                    if miktar > bakiye:
                        print("Yetersiz bakiye!")
                    else:
                        bakiye -= miktar
                        print(f"Kalan Bakiyeniz: {bakiye} TL")
                elif secim == "4":
                    print("Güvenli çıkış yapıldı. İyi günler!")
                    return
                else:
                    print("Geçersiz seçim.")
        else:
            deneme_hakki -= 1
            print(f"Hatalı PIN! Kalan hak: {deneme_hakki}")
    
    print("Kartınız bloke olmuştur. Lütfen şube ile iletişime geçin.")

# Programı çalıştır
atm_merkezi()
