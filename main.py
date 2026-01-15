import math
import csv
import os
import pandas as pd
class Hesap:
    def __init__(self,usernam):
        self.usernam = usernam
        with open('csv/veritabani.csv',mode="r",encoding="utf-8") as dosya:
            oku = csv.DictReader(dosya)
            for satir in oku:
                if satir["Kullanici_adi"] == self.usernam:
                    bakiye = satir["Bakiye"]  
    def paraCek(self):
        a = float(input("Ne Kadar Para Çekmek İstersiniz? "))
        
        df = pd.read_csv("csv/veritabani.csv")
        user_mask = df["Kullanici_adi"] == self.usernam
        
        try:
            bakiye = float(df.loc[user_mask, "Bakiye"].values[0])
            bakiye -= a
            df.loc[user_mask, "Bakiye"] = bakiye
            df.to_csv("csv/veritabani.csv", index=False)

            if bakiye > 0:
                print()
                print(f"Yeni bakiyeniz = {bakiye}")
            elif bakiye < 0: 
                bakiye = math.fabs(bakiye)
                print()
                print(f"Bankamıza {bakiye} tl borcunuz var.")
                bakiye = bakiye * -1
            else:
                bakiye = bakiye + 5
                print()
                print("Paran yokki al şu 5 lirayı evine erken dön.")
        except IndexError:
            print("Kullanıcı bulunamadı!")

    def paraYat(self):
        a = float(input("Ne Kadar Para Yatırmak İstersiniz? "))      
        
        df = pd.read_csv("csv/veritabani.csv")
        user_mask = df["Kullanici_adi"] == self.usernam
        
        try:
            bakiye = float(df.loc[user_mask, "Bakiye"].values[0])
            bakiye += a
            df.loc[user_mask, "Bakiye"] = bakiye
            df.to_csv("csv/veritabani.csv", index=False)

            if bakiye > 0:
                print()
                print(f"Yeni bakiyeniz = {bakiye}")
            elif bakiye < 0:
                bakiye = math.fabs(bakiye)
                print()
                print(f"""Yatırdığınız paradan borcunuzun bir kısmı tahsil edildi!
                      Bankamıza hala {bakiye} tl borcunuz var.
                      """)
                bakiye = bakiye * -1
            else:
                print()
                print(f"""Yatırdığınız Para ile borcunuz kapandı!!
                      Artık Bakiyeniz 0 TL.
                      """)
        except IndexError:
            print("Kullanıcı bulunamadı!")
class hspOlstr:
    def __init__(self,usernam,passw,kpassw):
        self.usernam = usernam
        self.passw = passw
        self.kpassw = kpassw
    def kayit(self):
        dic = dict()
        if self.passw != self.kpassw:
            print("Şifreler Eşleşmiyor!")
            return False
        dosya_adi = "csv/veritabani.csv"
        kullanici_var = False
        if os.path.exists(dosya_adi):
            with open(dosya_adi, mode="r", encoding="utf-8") as dosya:
                oku = csv.DictReader(dosya)
                for uN in oku:
                    if uN["Kullanici_adi"] == self.usernam:
                        kullanici_var = True
                        print("Kullanıcı adı zaten kullanımda!")
                        return False
            if kullanici_var:
                print(f"Kullanıcı adı ({self.usernam}) zaten kullanımda!")
                return False
            
            with open(dosya_adi, mode="a+", newline="", encoding="utf-8") as doosya:
                doosya.seek(0, os.SEEK_END)
                if doosya.tell() > 0:
                    doosya.seek(doosya.tell() - 1, os.SEEK_SET)
                    if doosya.read(1) != "\n":
                        doosya.write("\n")
                
                basliklar = ["Kullanici_adi", "Sifre","Bakiye"]
                yaz = csv.DictWriter(doosya, fieldnames=basliklar)
                
                if doosya.tell() == 0:
                    yaz.writeheader()
                
                yaz.writerow({
                    "Kullanici_adi" : self.usernam,
                    "Sifre" : self.passw,
                    "Bakiye" : 0
                })
                return True


class GirisYap:
    def __init__(self,k_adi,sifre):
        self.k_adi = k_adi
        self.sifre = sifre
    def giris_kntrl(self):
        with open('csv/veritabani.csv', mode="r",encoding="utf-8") as dosya:
            oku = csv.DictReader(dosya)
            for satir in oku:
                if satir["Kullanici_adi"] == self.k_adi:
                    if satir["Sifre"] == self.sifre:
                        return True
                    else:
                        return False
        return False
        
    while True:
        a = input("""
                  1- Giriş Yap
                  2- Kayıt Ol
                  3- Çıkış yap
                  Hangi İşlemi Yapmak İstersiniz? """)
        if a == "1":
            kadi = input("Kullanıcı Adınızı Giriniz: ")
            passw = input("Şifrenizi Giriniz: ")
            is_var = GirisYap(kadi,passw)
            if is_var.giris_kntrl():
                print("Giriş Başarılı, İşlem Sayfasına Yönlendiriliyorsunuz...\n")
                while True:
                    b = input("""
                        1- Para Çek
                        2- Para Yatır
                        3- Bakiye Görüntüle
                        4- Çıkış yap
                        Hangi İşlemi Yapmak İstersiniz: """)
                    if b == "1":
                        kullanici = Hesap(kadi)
                        kullanici.paraCek()
                    elif b == "2":
                        kullanici = Hesap(kadi)
                        kullanici.paraYat()
                    elif b == "3":
                        with open("csv/veritabani.csv",mode="r",encoding="utf-8") as dosya:
                            bakioku = csv.DictReader(dosya)
                            for satir in bakioku:
                                if satir["Kullanici_adi"] == kadi:
                                    print(f"Güncel Bakiyeniz: {satir['Bakiye']} Tl.")
                    elif b == "4":
                        break
                    else:
                        print("Hatalı Giriş Yaptınız!")
            else:
                print("Şifre veya Kullanıcı adı hatalı")
        elif a == "2":
            k_adi = input("Kullanıcı Adınızı Giriniz: ")
            sifre = input("Koymak İstediğiniz Şifreyi Yazınız: ")
            ksifre = input("Şifreyi Yeniden Giriniz: ")
            yeni_kullanici = hspOlstr(usernam=k_adi,passw=sifre,kpassw=ksifre)
            auth = yeni_kullanici.kayit()
            
            if auth:
                print("Kaydınız Başarılı Giriş Ekranına Yönlendiriliyorsunuz...\n")
            else:
                print("Kaydınız Başarısız Yeniden Deneyin...\n")
        elif a == "3":
            break
        else:
            print("Doğru Giriş Yapınız!!!")