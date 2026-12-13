import io
import random

with io.open("corpus.txt", encoding="utf-8") as f:
    KORPUS = f.read()

kata = KORPUS.lower().replace("′", "'").split()
tabel = {}
for i in range(len(kata) - 2):
    key = (kata[i], kata[i + 1])
    berikut = kata[i + 2]
    tabel.setdefault(key, {})
    tabel[key][berikut] = tabel[key].get(berikut, 0) + 1
    
def prediksi(sebelum):
    hitung = tabel.get(sebelum, None)
    if hitung is None:
        return None
    total = sum(hitung.values())
    return {k: v / total for k, v in hitung.items()}


def tampil(d):
    return "\n".join(f"  {k}: {round(v * 100, 1)}%" for k, v in d.items())


def generate(awal, panjang=30, temperature=1.0):
    sebelum = awal.lower().split()[-2:]
    hasil = list(sebelum)
    for _ in range(panjang):
        p = prediksi(tuple(sebelum))
        if p is None:
            break
        if temperature != 1.0:
            p = {k: v ** (1.0 / temperature) for k, v in p.items()}
        total = sum(p.values())
        p = {k: v / total for k, v in p.items()}
        pilihan = random.choices(list(p.keys()), weights=list(p.values()))[0]
        hasil.append(pilihan)
        sebelum = sebelum[1:] + [pilihan]
    return " ".join(hasil)


print(len(tabel), "jumlah key")

print("T=0.1:", generate("this is", temperature=0.1))
print("T=1.0:", generate("this is", temperature=1.0))
print("T=2.0:", generate("this is", temperature=2.0))

print()
print("=== mode chat (ketik quit untuk keluar) ===")
while True:
    user = input("you> ")
    if user.strip().lower() in ("quit", "exit"):
        break
    p = prediksi(tuple(user.lower().split()[-2:]))
    if p is None:
        kunci = random.choice(list(tabel.keys()))
        print("(key tidak ada di korpus, lanjut dari)", " ".join(kunci))
        print("bot:", generate(" ".join(kunci), panjang=25))
    else:
        print("bot:", generate(user, panjang=25))

