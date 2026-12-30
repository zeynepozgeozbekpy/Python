OGRENCI_SURE=15
AKADEMISYEN_SURE=30
GUNLUK_CEZA=5.0
kayitlar=[]
while True:
    # Uye tipini kontrol et
    uye_tipi=input("Lütfen üye tipinizi giriniz (ogrenci/akademisyen): ").strip().lower()
    if uye_tipi == "ogrenci":
        sinir_gun=OGRENCI_SURE
    elif uye_tipi == "akademisyen":
        sinir_gun=AKADEMISYEN_SURE
    else:
        print("Hatalı üye tipi girildi, işlem baştan başlatılıyor.")
        continue
    # Teslim edilen gun sayisini tam sayi olarak al
    teslim_gunu=int(input("Teslim edilen gün sayısı: "))
    # Ic ice if-else ile gecikme ve ceza hesaplama
    if teslim_gunu>sinir_gun:
        gecikme_gunu= teslim_gunu - sinir_gun
        ceza_tutari= float (gecikme_gunu) * GUNLUK_CEZA
    else:
        if teslim_gunu==sinir_gun:
            gecikme_gunu=0
        else:
            gecikme_gunu=0
        ceza_tutari=0.0
    ozet= f"{uye_tipi} | Gun : {teslim_gunu} | Gecikme: {gecikme_gunu} | Ceza: {ceza_tutari:.2f} TL"
    kayitlar.append(ozet)
    print(f"Gecikme: {gecikme_gunu} gün, Ceza: {ceza_tutari:.2f} TL, Toplam kayıt: {len(kayitlar)}")
    break