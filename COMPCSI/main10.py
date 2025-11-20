import os,time,random

a = random.randint(1,9)
b = random.randint(10,99)
c = random.randint(100,999)

while True:
    os.system("cls")
    print(f"{a} + {b}")
    jawab = int(input("Jawabannya?"))
    if jawab == a+b:
        os.system("cls")
        print("Benar!")
        print(f"Hasilnya adalah = {a+b}")
        break
    else :
        os.system("cls")
        print("Jawaban Anda Salah!")
        print("Coba Lagi!")
        time.sleep(2)
        continue