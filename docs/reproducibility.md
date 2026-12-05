# Panduan reproduksi

## Persyaratan

Python 3.11–3.13 dianjurkan, CPU. Instal `requirements.txt` atau `requirements-tested.txt` ditambah Jupyter jika ingin mendekati pengujian lokal. Versi rujukan Kaggle tercatat di `metadata/environment.json`; versi paket persis pada Kaggle tidak diasumsikan tersedia di semua indeks pip. Rscript opsional (base R saja); tanpa R, dua tabel pemeriksaan R diberi SKIP. Jangan menafsirkan SKIP sebagai PASS.

## Jupyter

Ekstrak paket; dari direktori repositori, jalankan `python -m pip install -r requirements.txt`, lalu `jupyter lab`. Notebook mencari data dan keluaran referensi dari direktori kerja atau direktori induknya. Atur `BAB10_REPO_ROOT` ke direktori repositori bila perlu. Notebook reproduksi menggunakan direktori keluaran baru setiap kali. Untuk mengganti lokasi, isi `BAB10_OUTPUT` ke direktori kosong di luar `outputs/`.

## Google Colab

Setelah URL publik tersedia, buka notebook melalui tombol Colab. Jika hanya ingin belajar, jalankan langsung (memerlukan akses UCI apabila data lokal tidak ditemukan). Untuk reproduksi lengkap dengan tabel referensi, jalankan sel tambahan di awal, setelah repositori publik tersedia:

```python
!git clone https://github.com/maroriver/applied-statistics-student-performance.git /content/bab10
import os
os.environ['BAB10_REPO_ROOT'] = '/content/bab10'
os.environ['BAB10_DATA_SOURCE'] = '/content/bab10/data'
%pip install -r /content/bab10/requirements.txt
```

Jika pemasangan paket mengganti versi yang sudah dimuat, restart runtime dan atur ulang environment variables sebelum menjalankan sel. Untuk R, cek `!Rscript --version`; jika tidak tersedia, gunakan lingkungan lokal atau Kaggle dengan R. Instalasi R di Colab bergantung pada image runtime. Tautan clone mengasumsikan nama repositori yang direncanakan; URL dan Colab belum diuji langsung sebelum publikasi.

## Kaggle

1. Buat Kaggle Dataset dari direktori repositori yang telah diekstrak, agar `data/student-por.csv`, `data/student-mat.csv` dan `outputs/tables/` tersedia bersama. Tambahkan sebagai input. Jika Kaggle menyimpan hanya ZIP, ekstrak ke direktori kerja terlebih dahulu.
2. Import notebook `.ipynb`, CPU, Internet sesuai kebutuhan. Gunakan sel konfigurasi sebelum sel analisis untuk jalur aktual, misalnya:

```python
import os
os.environ['BAB10_REPO_ROOT'] = '/kaggle/input/nama-dataset'  # ganti dengan lokasi aktual yang berisi data/ dan outputs/
os.environ['BAB10_DATA_SOURCE'] = os.environ['BAB10_REPO_ROOT'] + '/data'
os.environ['BAB10_REFERENCE_DIR'] = os.environ['BAB10_REPO_ROOT'] + '/outputs'
```

Notebook pembelajaran menerima CSV atau folder yang memuat `student-por.csv`. Notebook reproduksi menerima folder CSV, satu CSV bersama file pasangannya, atau ZIP data sumber yang sesuai. Keduanya memverifikasi hash; notebook reproduksi mensyaratkan kedua CSV. Jalankan Run All. Hasil baru berada di `/kaggle/working/runs/` secara default. Tidak dibutuhkan paket audit internal atau arsip ZIP Kaggle lama.

## Menjalankan R secara terpisah

Dari root repositori:

```bash
Rscript r/crosscheck.R data/student-por.csv results_R.csv
Rscript r/multiple_crosscheck.R /path/ke/run/r
```

Perintah kedua membutuhkan `design_A.csv` dan `design_B.csv` yang dihasilkan notebook reproduksi. Output ditulis ke folder run/r. Tidak perlu pustaka R tambahan.

## Verifikasi

```bash
python scripts/verify_integrity.py
python scripts/compare_results.py /path/ke/run
python scripts/compare_results.py /path/ke/run2 --reference /path/ke/run1
```

Kode keluar pembanding: 0 semua PASS, 1 ada FAIL, 2 ada SKIP tanpa FAIL. Pembanding memeriksa inventaris 48 CSV, kolom, baris, missing masks, angka dengan toleransi absolut/relatif (p-value kecil relatif), string, tanda PCA dan urutan kategori dengan frekuensi sama. Ia bukan bukti independensi eksekusi atau autentikasi kode. Simpan `metadata/scientific_results_summary.json`, versi perangkat lunak dan laporan validasi dari setiap run. Untuk reproduksi penuh gunakan sesi terpisah dengan data, seed dan metode yang sama. Jika hasil berbeda, laporkan perbedaan, bukan mengganti konfigurasi untuk mengejar kesamaan.

Distribusi referensi hanya berisi keluaran ilmiah yang dipilih; manifest paket dihitung ulang untuk berkas distribusi. Tidak memuat log pengembangan atau audit internal.
