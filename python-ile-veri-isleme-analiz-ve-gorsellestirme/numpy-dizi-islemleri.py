import numpy as np

dizi = np.arange(1, 101)
print("Dizi: ", dizi)

cift_sayilar = dizi[dizi % 2 == 0]
print("Çift sayılar: ", cift_sayilar)

print("Toplam:", np.sum(dizi))
print("Ortalama: ", np.mean(dizi))
print("Standart sapma: ", np.std(dizi))

buyuk_sayilar = dizi[dizi > 50]
print("50'den büyük sayılar: ", buyuk_sayilar)

kareler = dizi ** 2
print("Sayıların kareleri: ", kareler)

matris = dizi.reshape(10, 10)
print("10x10 Matris: ")
print(matris)