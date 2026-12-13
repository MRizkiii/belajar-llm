# Belajar LLM dari Nol

Project belajar cara kerja Large Language Model (LLM) dari nol — proyek, bukan teori.

## Stage 1 — N-gram predictor ✅

`ngram.py` — prediktor teks sederhana yang dibangun dari nol:

- **Korpus** → tokenisasi → **tabel frekuensi** (2 kata sebelumnya → kata berikutnya)
- **Probabilitas**: hitungan dibagi total → daftar peluang semua kata (0–1, total 100%)
- **Sampling**: `random.choices` — pilih acak sesuai bobot, bukan selalu yang terbesar
- **Temperature**: pangkat `1/temperature` sebelum undian — kecil = monoton, besar = acak
- **Training**: sekali waktu program dijalankan (loop baca korpus)
- **Generate**: loop prediksi kata demi kata, jendela geser 2 kata
- **Mode chat**: input → prediksi kelanjutan (fallback kalau key tidak ada)

Konsep LLM yang tercakup: next-word prediction, distribusi probabilitas, sampling/temperature, skala training.

## Stage 2 — Neural language model 🚧

`neural.py` — mengganti tabel frekuensi dengan neural network kecil:

- Dataset: pasangan (2 kata → kata berikutnya)
- Kata → angka (encoding)
- Parameter random → training loop → loss turun → generalisasi

Status: Step 1 (dataset) selesai.
