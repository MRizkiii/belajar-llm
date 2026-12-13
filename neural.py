import io

with io.open("corpus.txt", encoding="utf-8") as f:
    KORPUS = f.read()

kata = KORPUS.lower().replace("′", "'").split()

pasangan = []
for i in range(len(kata) - 2):
    pasangan.append(((kata[i], kata[i + 1]), kata[i + 2]))

print("jumlah contoh:", len(pasangan))
print("contoh awal:", pasangan[:5])