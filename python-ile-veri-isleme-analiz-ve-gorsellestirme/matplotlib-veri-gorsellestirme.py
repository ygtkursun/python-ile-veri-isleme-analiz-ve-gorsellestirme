import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ogrenci_verileri_temiz.csv")

dersler = ["Matematik", "Fizik", "Programlama"]
df["Not_Ortalamasi"] = df[dersler].mean(axis=1)

ders_ort = df[dersler].mean()
plt.figure(figsize=(8, 5))
plt.bar(ders_ort.index, ders_ort.values)
plt.title("Derslerin Not Ortalamaları")
plt.xlabel("Dersler")
plt.ylabel("Not Ortalaması")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("uygulama7_ders_ortalamalari.png", dpi=160)
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["Not_Ortalamasi"], bins=6, edgecolor="black")
plt.title("Öğrencilerin Genel Not Ortalamalarının Dağılımı")
plt.xlabel("Genel Not Ortalaması")
plt.ylabel("Öğrenci Sayısı")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("uygulama7_not_histogrami.png", dpi=160)
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["Devamsizlik"], df["Not_Ortalamasi"])
plt.title("Devamsızlık ile Genel Not Ortalaması Arasındaki İlişki")
plt.xlabel("Devamsızlık (gün)")
plt.ylabel("Genel Not Ortalaması")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("uygulama7_devamsizlik_scatter.png", dpi=160)
plt.show()

basarili = (df["Not_Ortalamasi"] >= 50).sum()
basarisiz = (df["Not_Ortalamasi"] < 50).sum()

plt.figure(figsize=(7, 5))
plt.pie(
    [basarili, basarisiz],
    labels=["Başarılı (50 ve üzeri)", "Başarısız (50 altı)"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Başarılı ve Başarısız Öğrenci Oranları")
plt.tight_layout()
plt.savefig("uygulama7_basari_pasta.png", dpi=160)
plt.show()

sinif_ort = df.groupby("Sinif")["Not_Ortalamasi"].mean().sort_index()
plt.figure(figsize=(8, 5))
plt.bar(sinif_ort.index, sinif_ort.values)
plt.title("Sınıfların Genel Not Ortalamaları")
plt.xlabel("Sınıflar")
plt.ylabel("Genel Not Ortalaması")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("uygulama7_sinif_ortalamalari.png", dpi=160)
plt.show()