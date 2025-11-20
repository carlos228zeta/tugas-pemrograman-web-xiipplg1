# import random dan os dan time
# import random dan os dan time
# buat variabel isinya random dari 1 sampai 10
# looping dimulai
# buat variabel input integer tebak
# jika variabel random dibawah var random maka
# outputnya tebakan terlalu rendah
# jika variabel random diatas var random maka
# outputnya tebakan terlalu tinggi
# jika tebak sama dengan var random
# outputnya tertebak! angkanya var random
# patahakn loopingnya

import random
import os
import time

os.system("cls")

angka = random.randint(1, 10)

while True:
    tebak = int(input("Tebak angka (1-10): "))

    if tebak < angka:
        print("Tebakan terlalu rendah")
    elif tebak > angka:
        print("Tebakan terlalu tinggi")
    else:
        print(f"Tertebak! Angkanya {angka}")
        break

    time.sleep(1)
