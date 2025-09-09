#kasus 1
def hitung_kecepatan(jarak, waktu):
  return jarak / waktu
print("kasus 1 kendaraan darat")
mobil_A = hitung_kecepatan(2000, 90)
motor_B = hitung_kecepatan(1500, 50)
sepeda_C = hitung_kecepatan(800, 40)
print (f"mobil A {mobil_A:.2f} m/s")
print (f"motor B {motor_B:.2f} m/s")
print (f"sepeda C {sepeda_C:.2f} m/s")
if mobil_A > motor_B and mobil_A > sepeda_C:
  print("mobil A tercepat")
elif motor_B > mobil_A and motor_B > sepeda_C:
  print("motor B tercepat")
else:
  print("sepeda C tercepat")

print()

print("kasus 2 atlet lari")
pelari_1 = hitung_kecepatan(400, 50)
pelari_2 = hitung_kecepatan(800, 120)
pelari_3 = hitung_kecepatan(100, 11)
print (f"pelari 1 {pelari_1:.2f} m/s")
print (f"pelari 2 {pelari_2:.2f} m/s")
print (f"prlari 3 {pelari_3:.2f} m/s")
if pelari_1 > pelari_2 and pelari_1 > pelari_3:
  print("pelari 1 tercepat")
elif pelari_2 > pelari_1 and pelari_2 > pelari_3:
  print("pelari 2 tercepat")
else:
  print("pelari 3 tercepat")

print()

print("kasus 3 transportasi umum")
kereta = hitung_kecepatan(5000, 180)
bus = hitung_kecepatan(3000, 120)
truk = hitung_kecepatan(2500, 120)
print (f"kereta {kereta:.2f} m/s")
print (f"bus {bus:.2f} m/s")
print (f"truk {truk:.2f} m/s")
if kereta > bus and kereta > truk:
  print("kereta tercepat")
elif bus > kereta and bus > truk:
  print("bus tercepat")
else:
  print("truk tercepat")

print()

print("kasus 4 udara, laut, dan darat")
drone = hitung_kecepatan(1200, 60)
kapal = hitung_kecepatan(5000, 120)
pemain_sepak_bola = hitung_kecepatan(60, 7)
print (f"drone {drone:.2f} m/s")
print (f"kapal {kapal:.2f} m/s")
print (f"pemain sepak bola {pemain_sepak_bola:.2f} m/s")
if drone > kapal and drone > pemain_sepak_bola:
  print("drone tercepat")
elif kapal > drone and kapal > pemain_sepak_bola:
  print("kapal tercepat")
else:
  print("pemain sepak bola tercepat")

       
