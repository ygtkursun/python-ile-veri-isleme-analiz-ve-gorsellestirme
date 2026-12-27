import pandas as pd

veriler = {
    "Ogrenci_No": list(range(1001, 1021)),
    "Ad": ["Ahmet", "Ayse", "Mehmet", "Zeynep", "Ali",
           "Elif", "Can", "Defne", "Ece", "Mert",
           "Deniz", "Kerem", "Selin", "Emir", "Duru",
           "Eren", "Ada", "Arda", "Mina", "Berk"],
    "Yas": [15, 15, 16, 15, 16, 15, 16, 15, 15, 16,
           15, 16, 15, 16, 15, 16, 15, 16, 15, 16],
    "Sinif": ["9-A"]*5 + ["9-B"]*5 + ["9-C"]*5 + ["9-D"]*5,
    "Matematik": [85, 72, 45, 90, 60, 78, 88, 55, 95, 40,
                  67, 82, 73, 91, 58, 80, 49, 86, 92, 64],
    "Fizik": [80, 68, 50, 92, 55, 75, 84, 60, 89, 42,
              70, 78, 76, 88, 62, 83, 45, 90, 94, 66],
    "Programlama": [95, 85, 40, 98, 70, 88, 92, 65, 99, 35,
                    78, 90, 82, 96, 72, 91, 48, 94, 97, 75],
    "Devamsizlik": [2, 3, 7, 1, 5, 4, 2, 8, 0, 9,
                    3, 2, 4, 1, 6, 2, 8, 1, 0, 5]
}

df = pd.DataFrame(veriler)
df.to_csv("ogrenci_verileri.csv", index=False, encoding="utf-8-sig")

df = pd.read_csv("ogrenci_verileri.csv")

print("İlk beş öğrenci:")
print(df.head())

print("Son beş öğrenci:")
print(df.tail())

print("Veri setinin boyutu:", df.shape)

dersler = ["Matematik", "Fizik", "Programlama"]
print("Ders ortalamaları:")
print(df[dersler].mean())

print(df[df["Programlama"] > 80])

print(df[df["Devamsizlik"] > 5])

df["Not_Ortalamasi"] = df[dersler].mean(axis=1)

df = df.sort_values(by="Not_Ortalamasi", ascending=False)
print(df[["Ad", "Not_Ortalamasi"]])

print(df.groupby("Sinif")["Not_Ortalamasi"].mean())

print(df[df["Not_Ortalamasi"] < 50])

df.to_csv("ogrenci_verileri_duzenlenmis.csv",
          index=False, encoding="utf-8-sig")