# for
# for ()
# for (start from, how many)
# for (start from, how many, step)

while True:
    cois = int(input("1. Ganjil\n2. Genap\n3. Keluar = "))
    
    if cois == 1:
        end = int(input("Mau sampai angka berapa? "))
        for i in range(1, end + 1, 2):
            print(i)

    elif cois == 2:
        end = int(input("Mau sampai angka berapa? "))
        for i in range(2, end + 1, 2):
            print(i)

    elif cois == 3:
        print("Keluar...")
        break

    else:
        print("Pilihan tidak valid!\n")
