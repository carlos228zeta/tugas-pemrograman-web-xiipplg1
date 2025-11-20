# nested = bersarang
# di dalam if / elif / else ada conditional

# CERITA HORROR

# main4.py
# Demon Slayer Interactive Story - Giyu & Tanjiro vs Akaza
# Dengan Good Ending (Akaza kepenggal) & Bad Ending

print("MALAM DI HUTAN SALJU")
print("Giyu dan Tanjiro berjalan di hutan gelap...")
print("Tiba-tiba muncul sosok iblis dengan aura kuat.")
print("Itu adalah... Akaza, Upper Moon 3!")
print()
print("1. Hadapi Akaza bersama Tanjiro")
print("2. Suruh Tanjiro mundur, Giyu melawan sendiri")
choice = int(input("= "))

if choice == 1:
    print("Tanjiro: 'Giyu-san! Aku akan bertarung bersamamu!'")
    print("Akaza: 'Menarik... dua pemburu dalam satu malam.'")
    print("Giyu: 'Water Breathing, Eleventh Form — Dead Calm!'")
    print("Tanjiro: 'Hinokami Kagura — Dance!'")

    print("Serangan api dan air berpadu membentuk pusaran besar!")
    print("Akaza menahan serangan itu dan melompat ke udara.")
    print("1. Serangan gabungan terakhir!")
    print("2. Bertahan dan menunggu celah")
    choice = int(input("= "))

    if choice == 1:
        print("Giyu: 'Sekarang, Tanjiro!'")
        print("Tanjiro melompat dengan pedang menyala merah...")
        print("Serangan gabungan menghantam Akaza tepat di lehernya!")
        print("Kepala Akaza terlepas dan tubuhnya hancur menjadi abu.")
        print("Tanjiro: 'Kita berhasil, Giyu-san!'")
        print("GOOD ENDING = Akaza berhasil dikalahkan, malam pun berakhir tenang.")
    else:
        print("Giyu dan Tanjiro menunggu celah...")
        print("Tapi Akaza terlalu cepat! Ia menyerang balik tanpa ampun!")
        print("Tanjiro terlempar jauh dan Giyu tertusuk di bahu.")
        print("Akaza menatap mereka lalu pergi dalam kabut.")
        print("BAD ENDING = Pertarungan gagal, Akaza melarikan diri dengan tawa dingin.")
else:
    print("Giyu: 'Tanjiro, mundurlah. Aku akan melawannya sendiri.'")
    print("Akaza: 'Heh... aku suka semangatmu.'")
    print("Giyu: 'Water Breathing, Fifth Form — Blessed Rain After the Drought...'")
    print("Giyu menebas perlahan, tapi tegas...")

    print("1. Tebasan penuh belas kasihan")
    print("2. Tebasan bertahan sambil menunggu celah")
    choice = int(input("= "))

    if choice == 1:
        print("Giyu menebas leher Akaza dengan gerakan tenang.")
        print("Akaza menutup mata dan tersenyum tipis...")
        print("Kepalanya terlepas, tubuhnya hancur menjadi abu di bawah sinar fajar.")
        print("Giyu: 'Istirahatlah dengan tenang, Akaza.'")
        print("GOOD ENDING = Akaza dikalahkan dengan penuh kehormatan.")
    else:
        print("Giyu mencoba bertahan, tapi Akaza terlalu kuat!")
        print("Satu pukulan menghancurkan pedang Giyu!")
        print("Giyu terlempar ke belakang, tak sadarkan diri...")
        print("Tanjiro datang terlambat melihat Akaza menghilang di kegelapan.")
        print("BAD ENDING = Akaza menang kali ini, tapi perang belum berakhir.")
