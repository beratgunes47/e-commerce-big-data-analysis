# pylint: disable=all
import csv 
import pandas as pd
from collections import Counter

#generator ile veriyi okuma
def veri_yukleyici(dosya_yolu):
    with open(dosya_yolu,mode="r",encoding='ISO-8859-1') as f:
        okuyucu = csv.DictReader(f)
        for satir in okuyucu:
            yield satir

#veri hakkında bilgi almal için next ile ilk satırı çağırmak 
veri_akisi = veri_yukleyici("data/data.csv")
#print(next(veri_akisi))


#veri setindeki 20 tane satırı filtreleyip genrator ile sunma

#temiz_satirlar = (satir for satir in veri_akisi if satir["Description"].strip() and  int(satir["Quantity"]) > 0)
#temiz_20_satir = [next(temiz_satirlar) for _ in range(20)]
#print(f"--- TOPLAM {len(temiz_20_satir)} SATIR BAŞARIYLA FİLTRELENDİ ---")
#for i, satir in enumerate(temiz_20_satir, 1):
#    print(f"{i}. Sipariş -> Müşteri: {satir['CustomerID']}, Ürün: {satir['Description']}, Adet: {satir['Quantity']}")


# generator motoru kurarak 20 satırın toplam cirosunu buldum deney yaptım 
#toplam_satis = (int(satir["Quantity"]) * float(satir["UnitPrice"]) for satir in veri_akisi if int(satir["Quantity"]) and float(satir["UnitPrice"]))
#toplam_ciro = [next(toplam_satis) for _ in range(20)]
#toplam_ciroo = sum(toplam_ciro)
#print(f"--- TOPLAM {len(toplam_ciro)} SATIRIN TOPLAM CİROSU ---")
#print(toplam_ciroo)


#dev veri setinin 20 satıtırıyla bir analitik akış denemesi yaptım generator motoru kurarak 
#analitik_akis = ({
#    "Müşteri numarası":satir['CustomerID'],
#    "Ürün bilgisi":satir["Description"],
#    "Toplam tutar":int(satir["Quantity"]) * float(satir["UnitPrice"]),
#    "Satış saati":int(satir["InvoiceDate"].split()[1].split(":")[0])}
#      for satir in temiz_20_satir) 
#analitik= [next(analitik_akis) for _ in range(20)]
#print("----------------------")
#for siparis in analitik:
#    print(siparis)


analitik_akis = ({
    "CustomerID":satir['CustomerID'],
    "Description":satir["Description"],
    "Quantity": int(satir["Quantity"]),
    "Country": satir["Country"],
    "Toplam tutar":int(satir["Quantity"]) * float(satir["UnitPrice"]),
    "Satış saati":int(satir["InvoiceDate"].split()[1].split(":")[0])}
      for satir in veri_akisi if satir["CustomerID"] and satir["Description"].strip() and int(satir["Quantity"]) > 0) 



paket_listesi_100 = []
toplam_ciro_kumbarasi = 0.0
saat_listesi_kumbarası = []
urun_listesi_kumbarası = []
ulke_ciro_kumbarası = {}
while True:
    try:
        paket_listesi_100.append(next(analitik_akis))

        if len(paket_listesi_100) == 100000:
            df = pd.DataFrame(paket_listesi_100)
            toplam_ciro_kumbarasi += df["Toplam tutar"].sum()
            saat_listesi_kumbarası.extend(df["Satış saati"])
            tekrarlar = df["Description"].repeat(df["Quantity"].astype(int)).tolist()
            urun_listesi_kumbarası.extend(tekrarlar)
            paket_ulke_ciro = df.groupby("Country")["Toplam tutar"].sum()
            for ulke, ciro in paket_ulke_ciro.items():
                ulke_ciro_kumbarası[ulke] = ulke_ciro_kumbarası.get(ulke, 0.0) + ciro
            print(df.head())
            paket_listesi_100.clear()
            print("100 bin satır başarıyla paketlendi")
#            break
    except StopIteration:
        if paket_listesi_100:
            df_son = pd.DataFrame(paket_listesi_100)
            toplam_ciro_kumbarasi += df_son["Toplam tutar"].sum()
            saat_listesi_kumbarası.extend(df_son["Satış saati"])
            tekrarlar = df_son["Description"].repeat(df_son["Quantity"].astype(int)).tolist()
            urun_listesi_kumbarası.extend(tekrarlar)
            paket_ulke_ciro = df_son.groupby("Country")["Toplam tutar"].sum()
            for ulke, ciro in paket_ulke_ciro.items():
                ulke_ciro_kumbarası[ulke] = ulke_ciro_kumbarası.get(ulke, 0.0) + ciro
    
            print(df_son.head()) 

        print(f"İşlem bitti! Toplam toplanan satır sayısı: {len(paket_listesi_100)}")
        print("işlem tamamlandı.")
        break

print(f"analiz sonucu ciro  : 550 Bin Satırlık Dosyadaki Toplam Ciro: {toplam_ciro_kumbarasi:.2f} £")

saat_raporu = Counter(saat_listesi_kumbarası)
en_populer_saat, siparis_adedi = saat_raporu.most_common(1)[0]
print(f"analiz sonucu en popüler satış saati: Saat {en_populer_saat}:00 (Bu saatte {siparis_adedi} adet sipariş alınmış)")

urun_raporu1 = Counter(urun_listesi_kumbarası)
en_popüler_ürün1, sipariş_adedi2 = urun_raporu1.most_common(1)[0]
print(f"analiz sonucu en popüler ürün: {en_popüler_ürün1} isimli üründür ( toplam {sipariş_adedi2} adet sipariş alınmış)")

urun_raporu2 = Counter(urun_listesi_kumbarası)
en_popüler_ürün2, sipariş_adedi3 = urun_raporu2.most_common(2)[1]
print(f"analiz sonucu en popüler 2. ürün: {en_popüler_ürün2} isimli üründür ( toplam {sipariş_adedi3} adet sipariş alınmış)")

urun_raporu3 = Counter(urun_listesi_kumbarası)
en_popüler_ürün3, sipariş_adedi4 = urun_raporu3.most_common(3)[2]
print(f"analiz sonucu en popüler 3. ürün: {en_popüler_ürün3} isimli üründür ( toplam {sipariş_adedi4} adet sipariş alınmış)")


en_cok_kazandiran_ulke = max(ulke_ciro_kumbarası, key=ulke_ciro_kumbarası.get)
ulke_cirosu = ulke_ciro_kumbarası[en_cok_kazandiran_ulke]
print(f" analiz sonucu en çok ciro getiren ülke: {en_cok_kazandiran_ulke} ({ulke_cirosu:.2f} £ ciro.)")

