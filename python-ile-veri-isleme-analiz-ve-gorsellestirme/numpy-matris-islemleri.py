import numpy as np

A = np.random.randint(1, 20, (3, 3))
B = np.random.randint(1, 20, (3, 3))

print("Birinci Matris (A): ")
print(A)

print("İkinci Matris (B): ")
print(B)

print("Toplama: ")
print(A + B)

print("Çıkarma: ")
print(A - B)

print("Eleman bazlı çarpma: ")
print(A * B)

print("Matris çarpımı: ")
print(np.dot(A, B))

print("A matrisinin transpozu: ")
print(A.T)

print("A matrisinin satır ortalamaları:")
print(np.mean(A, axis=1))

print("A matrisinin sütun ortalamaları:")
print(np.mean(A, axis=0))