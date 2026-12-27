import numpy as np

notlar = np.random.randint(0, 101, (30, 5))

print("Sınav Notları: ")
print(notlar)

ogrenci_ortalamalari = np.mean(notlar, axis=1)

print("Öğrenci Ortalamaları: ")
print(ogrenci_ortalamalari)

sinav_ortalamalari = np.mean(notlar, axis=0)

print("Sınav Ortalamaları: ")
print(sinav_ortalamalari)

en_yuksek = np.argmax(ogrenci_ortalamalari)

print("En başarılı öğrenci: ", en_yuksek + 1)
print("Ortalaması: ", ogrenci_ortalamalari[en_yuksek])

basarisiz = np.where(ogrenci_ortalamalari < 50)[0]

print("Ortalaması 50'nin altında olan öğrenciler: ")
print(basarisiz + 1)

en_zor = np.argmin(sinav_ortalamalari)
en_kolay = np.argmax(sinav_ortalamalari)

print("En zor sınav: ", en_zor + 1)
print("En kolay sınav: ", en_kolay + 1)

yuksek_notlar = np.sum(notlar >= 85)

print("85 ve üzeri notların sayısı: ", yuksek_notlar)