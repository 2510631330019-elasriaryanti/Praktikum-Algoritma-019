# Kasus 1

A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

# penjumlahan
C_jumlah = [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]
# perkalian
C_kali = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
# transpose
A_T = [[A[j][i] for j in range(2)] for i in range(2)]
B_T = [[B[j][i] for j in range(2)] for i in range(2)]

print("Hasil Penjumlahan Matriks A + B:")
for row in C_jumlah: print(row)
print("\nHasil Perkalian Matriks A x B:")
for row in C_kali: print(row)
print("\nTranspose Matriks A:")
for row in A_T: print(row)
print("\nTranspose Matriks B:")
for row in B_T: print(row)
print("Hasil Penjumlahan Matriks A + B:")
[6, 8]
[10, 12]

print("Hasil Perkalian Matriks A x B:")
[19, 22]
[43, 50]

print("\nTranspose Matriks A:")
[1, 3]
[2, 4]

print("\nTranspose Matriks B:")
[5, 7]
[6, 8]

# Kasus 2
A = [[1,2,3],
     [4,5,6]]

B = [[7,8],
     [9,10],
     [11,12]]

# penjumlahan: tidak bisa (ukuran berbeda)
C_kali = [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(2)] for i in range(2)]
A_T = [[A[j][i] for j in range(2)] for i in range(3)]
B_T = [[B[j][i] for j in range(3)] for i in range(2)]

print("Hasil Perkalian Matriks A x B:")
for row in C_kali: print(row)
print("\nTranspose Matriks A:")
for row in A_T: print(row)
print("\nTranspose Matriks B:")
for row in B_T: print(row)
print("Hasil Perkalian Matriks A x B:")
[58, 64]
[139, 154]

print("\nTranspose Matriks A:")
[1, 4]
[2, 5]
[3, 6]

print("\nTranspose Matriks B:")
[7, 9, 11]
[8, 10, 12]

# Kasus 3
A = [[1,2,3],
     [4,5,6],
     [7,8,9]]

B = [[9,8,7],
     [6,5,4],
     [3,2,1]]

C_jumlah = [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
C_kali = [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
A_T = [[A[j][i] for j in range(3)] for i in range(3)]
B_T = [[B[j][i] for j in range(3)] for i in range(3)]

print("Hasil Penjumlahan Matriks A + B:")
for row in C_jumlah: print(row)
print("\nHasil Perkalian Matriks A x B:")
for row in C_kali: print(row)
print("Hasil Penjumlahan Matriks A + B:")
[10, 10, 10]
[10, 10, 10]
[10, 10, 10]

print("Hasil Perkalian Matriks A x B:")
[30, 24, 18]
[84, 69, 54]
[138, 114, 90]
# Kasus 4

A = [[1,2],
     [3,4],
     [5,6]]

B = [[6,5],
     [4,3],
     [2,1]]

# penjumlahan bisa, perkalian tidak bisa
C_jumlah = [[A[i][j] + B[i][j] for j in range(2)] for i in range(3)]
A_T = [[A[j][i] for j in range(3)] for i in range(2)]
B_T = [[B[j][i] for j in range(3)] for i in range(2)]

print("Hasil Penjumlahan Matriks A + B:")
for row in C_jumlah: print(row)
print("\nPerkalian tidak bisa dilakukan (ukuran tidak sesuai)")
print("\nTranspose Matriks A:")
for row in A_T: print(row)
print("\nTranspose Matriks B:")
for row in B_T: print(row)
print("Hasil Penjumlahan Matriks A + B:")
[7, 7]
[7, 7]
[7, 7]

print("\nPerkalian tidak bisa dilakukan (ukuran tidak sesuai)")

print("\nTranspose Matriks A:")
[1, 3, 5]
[2, 4, 6]

print("\nTranspose Matriks B:")
[6, 4, 2]
[5, 3, 1]
