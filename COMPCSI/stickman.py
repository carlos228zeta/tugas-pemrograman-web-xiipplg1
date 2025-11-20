import os
import time
import itertools
import random
import sys

FPS = 8
DEMO_SECONDS = 10
CLEAR_CMD = 'cls' if os.name == 'nt' else 'clear'
WIDTH = 20

def clear():
    os.system(CLEAR_CMD)

def show(frame):
    clear()
    print(frame)

def repeat_frames_for_duration(frames, seconds, fps=FPS):
    total_frames = int(seconds * fps)
    cyc = itertools.cycle(frames)
    for _ in range(total_frames):
        yield next(cyc)

def pose(head="O", left_arm="/", body="|", right_arm="\\", left_leg="/", right_leg="\\", offset=0):
    pad = " " * offset
    return f"{pad}  {head}\n{pad} {left_arm}{body}{right_arm}\n{pad} {left_leg} {right_leg}"

def anim_wave(offsets=range(0, WIDTH, 2)):
    frames = []
    arm_positions = [("/", "|", "\\"), ("\\", "|", "/"), ("-", "|", "-")]
    for off in offsets:
        for a in arm_positions:
            frames.append(pose("O", a[0], "|", a[2], "/", "\\", off))
    return frames

def anim_dance():
    frames = []
    combos = [
        ("O","/","|","\\","/","\\"),
        ("O","\\","|","/","\\","/"),
        ("O","/","|","\\","|","|"),
        ("O","\\","|","/","|","|"),
    ]
    for c in combos:
        frames.append(pose(*c, offset=5))
    for i in range(6):
        frames.append(pose("O", "/" if i%2==0 else "\\", "|",
                           "\\" if i%2==0 else "/", "/" if i%3==0 else "|",
                           "\\" if i%3==0 else "|", 3+i))
    return frames

def anim_jump():
    frames = []
    frames.append(pose("O", "/", "-", "\\", "/", "\\", 6))
    for h in range(3):
        frames.append(pose("O", "/", "|", "\\", " ", " ", 6))
    frames += [pose("O", "\\", "-", "/", "/", "\\", 6)] * 2
    frames.append(pose("O", "/", "|", "\\", "/", "\\", 6))
    return frames

def anim_spin():
    frames = []
    spin_states = [
        ("O","/","|","\\"),
        ("O","-","/","-"),
        ("O","\\","|","/"),
        ("O","-","\\","-")
    ]
    for s in spin_states:
        frames.append(pose(s[0], s[1], s[2], s[3], "/", "\\", 8))
    return frames

def anim_run():
    frames = []
    for i in range(0, WIDTH, 2):
        if i%4==0:
            frames.append(pose("O","/","|","\\","/"," ",i))
        else:
            frames.append(pose("O","\\","|","/"," ","\\",i))
    return frames

def anim_sword():
    frames = []
    swords = ["|==>", "|=>", "|==>"]
    for i, s in enumerate(swords*4):
        frames.append(pose("O","/","|","\\","/","\\",5+i%3))
    return frames

def anim_swim():
    frames = []
    w = ["~ ~", "~   ~", "~~~"]
    for i in range(12):
        head = "o" if i%3==0 else "O"
        frames.append("   " + w[i%3] + "\n  " +
                      pose(head, "<", "|", ">", " ", " ", 0))
    return [f"{i+1}\n{frame}" for i,frame in enumerate(frames)]

def anim_yoga():
    frames = []
    poses = [
        ("O","/","|","\\","/","\\"),
        ("O","-","|","-","|","|"),
        ("O","\\","|","/","|","|"),
    ]
    for p in poses:
        frames.append(pose(*p, offset=4))
    return frames

def anim_sleep():
    frames = []
    frames.append("   zZz\n" + pose("-", " ", "=", " ", "/", "\\", 6))
    frames.append("    z\n" + pose("-", " ", "=", " ", "/", "\\", 6))
    frames.append("   ZzZ\n" + pose("-", " ", "=", " ", "/", "\\", 6))
    return frames

def anim_cheer():
    frames = []
    for i in range(6):
        la = "^" if i%2==0 else "/"
        ra = "^" if i%2==0 else "\\"
        frames.append(pose("O", la, "|", ra, "/", "\\", 5))
    return frames

ANIMATIONS = {
    "wave": anim_wave(),
    "dance": anim_dance(),
    "jump": anim_jump(),
    "spin": anim_spin(),
    "run": anim_run(),
    "sword": anim_sword(),
    "yoga": anim_yoga(),
    "sleep": anim_sleep(),
    "cheer": anim_cheer(),
}

def list_animations():
    for i, k in enumerate(ANIMATIONS.keys(), 1):
        print(f"{i}. {k}")

def demo_animation(name, seconds=DEMO_SECONDS, fps=FPS):
    frames = ANIMATIONS.get(name)
    if frames is None:
        print("Animasi tidak ditemukan.")
        return
    for f in repeat_frames_for_duration(frames, seconds, fps):
        show(f)
        time.sleep(1.0 / fps)

def demo_all(shuffle=True):
    names = list(ANIMATIONS.keys())
    if shuffle:
        random.shuffle(names)
    try:
        for name in names:
            print(f"=== Demo: {name} ({DEMO_SECONDS} detik) ===")
            time.sleep(0.7)
            demo_animation(name)
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nDemo dihentikan oleh pengguna.")

def interactive_menu():
    while True:
        clear()
        print("=== Stickman Many Demos ===")
        print("1. Demo otomatis")
        print("2. Pilih animasi")
        print("3. Ubah konfigurasi")
        print("4. Keluar")
        choice = input("> ")

        if choice == "1":
            demo_all(True)
            input("\nEnter untuk kembali.")

        elif choice == "2":
            clear()
            print("Pilih animasi:")
            list_animations()
            sel = input("Nama atau nomor: ")
            if sel.isdigit():
                idx = int(sel)-1
                keys = list(ANIMATIONS.keys())
                if 0 <= idx < len(keys):
                    name = keys[idx]
                else:
                    print("Nomor tidak valid.")
                    time.sleep(1)
                    continue
            else:
                name = sel.strip()
            demo_animation(name)
            input("\nEnter untuk kembali.")

        elif choice == "3":
            try:
                global FPS, DEMO_SECONDS
                fps_in = input(f"FPS saat ini {FPS}. FPS baru (enter=skip): ")
                dur_in = input(f"Durasi demo {DEMO_SECONDS}s. Durasi baru (enter=skip): ")

                if fps_in.strip():
                    FPS = max(1, int(fps_in))
                if dur_in.strip():
                    DEMO_SECONDS = max(1, int(dur_in))

                print("Konfigurasi disimpan.")
                time.sleep(1)
            except:
                print("Input tidak valid.")
                time.sleep(1)

        elif choice == "4":
            print("Keluar.")
            break
        else:
            print("Pilihan tidak valid.")
            time.sleep(1)

if __name__ == "__main__":
    try:
        interactive_menu()
    except KeyboardInterrupt:
        print("\nDibatalkan.")
        sys.exit(0)
