import pandas as pd
import numpy as np
import re

df = pd.read_csv("ogrenci_verileri.csv")

hatalı = df.copy()

hatalı.loc[hatalı["Ogrenci_No"] == 1002, "Matematik"] = np.nan
hatalı.loc[hatalı["Ogrenci_No"] == 1005, "Fizik"] = np.nan
hatalı.loc[hatalı["Ogrenci_No"] == 1007, "Yas"] = np.nan
hatalı.loc[hatalı["Ogrenci_No"] == 1010, "Programlama"] = 125
hatalı.loc[hatalı["Ogrenci_No"] == 1012, "Matematik"] = -8
hatalı.loc[hatalı["Ogrenci_No"] == 1003, "Sinif"] = "9 a"
hatalı.loc[hatalı["Ogrenci_No"] == 1008, "Sinif"] = "9-b"
hatalı.loc[hatalı["Ogrenci_No"] == 1014, "Sinif"] = "9/C"

hatalı = pd.concat(
    [hatalı, hatalı[hatalı["Ogrenci_No"] == 1004]],
    ignore_index=True
)

hatalı.to_csv("ogrenci_verileri_hatali.csv", index=False)

print("Eksik veri sayıları:")
print(hatalı.isnull().sum())

temiz = hatalı.drop_duplicates(subset="Ogrenci_No", keep="first").copy()

def sinif_duzenle(deger):
    deger = str(deger).strip().upper().replace("/", "-").replace(" ", "")
    eslesme = re.fullmatch(r"(\\d+)-?([A-Z])", deger)
    if eslesme:
        return eslesme.group(1) + "-" + eslesme.group(2)
    return deger

temiz["Sinif"] = temiz["Sinif"].apply(sinif_duzenle)

dersler = ["Matematik", "Fizik", "Programlama"]

for ders in dersler:
    temiz.loc[~temiz[ders].between(0, 100), ders] = np.nan

temiz["Yas"] = temiz["Yas"].fillna(temiz["Yas"].median())

for ders in dersler:
    temiz[ders] = temiz[ders].fillna(temiz[ders].median())

temiz.to_csv("ogrenci_verileri_temiz.csv", index=False)

print("Temizleme sonrası eksik veri sayıları:")
print(temiz.isnull().sum())
print("Temizlenmiş veri seti:")
print(temiz)