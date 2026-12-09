# Statistika Komputasi dengan Python dan R

Repositori pendamping **Bab 10 — Statistika Komputasi dan Pemanfaatan Software dalam Analisis Data** dalam buku *Statistika Terapan untuk Analisis Data: Konsep, Metode, dan Implementasi*.

**Penulis:** Jarot Budiasto  
**Edisi kode:** 1.0.0 · **Analisis referensi:** 1.0.2 · **Data:** UCI Student Performance

Materi ini membantu pembaca mempelajari statistika komputasi melalui studi kasus prestasi akademik siswa. Kode, data, hasil analisis, dan panduan tersedia untuk pembelajaran mandiri, praktikum, maupun reproduksi hasil yang dibahas dalam buku. Fokusnya adalah estimasi, inferensi, pemodelan statistik, serta pemahaman ketidakpastian hasil.

## Mulai dari sini

Pembaca yang baru mempelajari statistika komputasi disarankan memulai dari notebook pembelajaran. Notebook reproduksi lengkap dapat digunakan setelah memahami konsep dasar atau ketika ingin memeriksa kembali hasil empiris dalam buku.

| Materi | Isi dan tujuan |
|---|---|
| [Notebook pembelajaran](notebooks/01_student_performance_tutorial.ipynb) | Penjelasan metode, contoh kode, interpretasi, dan latihan. |
| [Notebook reproduksi lengkap](notebooks/02_reproducible_statistical_analysis.ipynb) | Analisis lengkap, diagnostik, sensitivitas, pemeriksaan Python–R, dan pembandingan keluaran referensi. |
| [Panduan reproduksi](docs/reproducibility.md) | Persyaratan perangkat lunak, konfigurasi Colab, Kaggle, Jupyter, dan pemeriksaan hasil. |
| [Pemetaan tabel dan gambar](docs/chapter_mapping.md) | Hubungan antara berkas keluaran analisis dan tabel serta gambar dalam bab. |

### Google Colab

Google Colab dapat digunakan untuk memulai praktik melalui peramban tanpa memasang Python pada komputer sendiri. Pilih salah satu notebook:

| Notebook | Akses |
|---|---|
| Pembelajaran | [![Buka di Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maroriver/applied-statistics-student-performance/blob/main/notebooks/01_student_performance_tutorial.ipynb) |
| Reproduksi lengkap | [![Buka di Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maroriver/applied-statistics-student-performance/blob/main/notebooks/02_reproducible_statistical_analysis.ipynb) |

**Untuk pembelajaran:** buka notebook, gunakan runtime Python dengan CPU, lalu jalankan sel secara berurutan. Notebook mencoba mengunduh data dari UCI jika data lokal tidak tersedia. Jika diperlukan, pasang dependensi sesuai panduan.

**Untuk reproduksi lengkap:** gunakan sesi baru. Tambahkan sel berikut sebelum sel konfigurasi pertama agar data, skrip, dan keluaran referensi tersedia dalam sesi Colab:

```python
!git clone https://github.com/maroriver/applied-statistics-student-performance.git /content/bab10
import os
os.environ['BAB10_REPO_ROOT'] = '/content/bab10'
os.environ['BAB10_DATA_SOURCE'] = '/content/bab10/data'
os.environ['BAB10_REFERENCE_DIR'] = '/content/bab10/outputs'
%pip install -r /content/bab10/requirements.txt
```

Jika direktori `/content/bab10` sudah ada, gunakan salinan yang tersedia atau mulai sesi baru; jangan melakukan kloning ulang ke direktori yang tidak kosong. Jika instalasi paket meminta restart runtime, mulai ulang runtime dan tetapkan kembali variabel lingkungan sebelum menjalankan notebook. Pemeriksaan lintas bahasa memerlukan `Rscript` yang tersedia pada lingkungan eksekusi.

### Jupyter pada komputer lokal

Unduh repositori melalui **Code → Download ZIP**, lalu ekstrak berkas tersebut, atau gunakan Git:

```bash
git clone https://github.com/maroriver/applied-statistics-student-performance.git
cd applied-statistics-student-performance
```

Python 3.11–3.13 dianjurkan. Dari direktori utama repositori, buat lingkungan virtual:

```bash
python -m venv .venv
```

Aktifkan lingkungan sesuai sistem operasi:

- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

Kemudian pasang pustaka dan buka JupyterLab:

```bash
python -m pip install -r requirements.txt
jupyter lab
```

Buka notebook dalam direktori `notebooks/`, pilih kernel Python yang sesuai, lalu jalankan seluruh sel dari awal. CPU sudah memadai. Untuk pemeriksaan lintas bahasa, pasang R dan pastikan `Rscript` dapat dijalankan dari terminal.

### Kaggle

1. Unduh dan ekstrak repositori, lalu unggah sebagai Kaggle Dataset agar direktori `data/` dan `outputs/` tersedia bersama.
2. Impor notebook `.ipynb` dari direktori `notebooks/` dan tambahkan dataset tersebut sebagai input.
3. Pilih CPU (Accelerator: None), sesuaikan lokasi data mengikuti [panduan reproduksi](docs/reproducibility.md), kemudian jalankan seluruh sel.

Akses internet diperlukan apabila data atau dependensi harus diunduh. Hasil notebook reproduksi secara bawaan disimpan di `/kaggle/working/runs/`.

## Data dan cakupan metode

Studi kasus menggunakan [UCI Student Performance](https://doi.org/10.24432/C5TG7T), yang memuat data dua mata pelajaran dari dua sekolah di Portugal.

| Berkas | Observasi | Penggunaan |
|---|---:|---|
| [`student-por.csv`](data/student-por.csv) | 649 | Analisis utama bahasa Portugis |
| [`student-mat.csv`](data/student-mat.csv) | 395 | Analisis sensitivitas terhadap konteks matematika |

Kedua berkas memiliki siswa yang berpotensi sama sehingga tidak diperlakukan sebagai dua sampel independen untuk validasi eksternal. CSV asli dipertahankan tanpa perubahan. Atribusi, lisensi, dan [kamus data](data/data_dictionary.csv) dapat ditemukan pada direktori [`data/`](data/).

Materi mencakup:

- Persiapan data dan analisis data eksploratif.
- Simulasi Monte Carlo, distribusi pengambilan sampel, bootstrap (persentil dan BCa), jackknife, serta uji permutasi.
- Optimasi numerik dan metode kuadrat terkecil.
- Uji-t Welch, uji-t berpasangan, ANOVA Welch, pengujian nonparametrik, korelasi, dan penyesuaian nilai p Holm.
- Regresi linear, galat baku HC3, diagnostik, VIF/GVIF, dan analisis sensitivitas.
- Analisis komponen utama (PCA) dan pemeriksaan kesesuaian numerik Python–R.

Rincian metode dan asumsi tersedia dalam [dokumentasi metode statistik](docs/statistical_methods.md) dan [keterbatasan analisis](docs/limitations.md).

## Hasil analisis referensi

Berikut beberapa hasil dari notebook reproduksi lengkap sebagai acuan ketika mengikuti pembahasan buku.

| Indikator | Nilai |
|---|---:|
| Rata-rata G3 (nilai akhir) | 11,9060 |
| Interval kepercayaan 95% analitis untuk rata-rata G3 | [11,6570; 12,1550] |
| Galat baku bootstrap rata-rata G3 | 0,1253 |
| Nilai p permutasi untuk perbedaan rata-rata F–M | 0,001200 |
| R² Model A | 0,3203 |
| R² Model B | 0,8547 |
| Variasi kumulatif PC1 dan PC2 | 75,43% |

![Distribusi nilai akhir siswa](outputs/figures/F04_grade_distribution.png)

*Distribusi nilai akhir (G3) pada data bahasa Portugis.*

Seluruh keluaran referensi tersedia pada [`outputs/`](outputs/), termasuk [tabel](outputs/tables/), [gambar](outputs/figures/), dan [diagnostik](outputs/diagnostics/). Gunakan [pemetaan tabel dan gambar](docs/chapter_mapping.md) untuk menemukan hasil yang dibahas dalam buku. Tata letak gambar pada buku dapat berbeda dari visualisasi asli, tanpa mengubah hasil statistik yang disajikan.

Notebook pembelajaran menggunakan kode yang lebih ringkas. Hasil pengambilan sampel ulang dapat sedikit berbeda karena aliran bilangan acak yang berbeda. Gunakan notebook reproduksi lengkap untuk membandingkan hasil dengan acuan.

## Struktur repositori

```text
applied-statistics-student-performance/
├── notebooks/             # Notebook pembelajaran dan reproduksi
├── data/                  # CSV sumber, kamus data, atribusi
├── outputs/               # Tabel, gambar, diagnostik, data olahan referensi
├── r/                     # Skrip pemeriksaan statistik menggunakan R
├── docs/                  # Panduan, metode, keterbatasan, pemetaan, validasi
├── metadata/              # Lingkungan komputasi, provenance, checksum
├── scripts/               # Pemeriksaan integritas dan pembandingan hasil
├── tests/                 # Pengujian keluaran referensi
├── requirements.txt       # Rentang dependensi Python
├── requirements-tested.txt
├── CITATION.cff
└── LICENSE
```

## Reprodusibilitas dan pemeriksaan hasil

Notebook reproduksi menggunakan seed utama 42, 10.000 replikasi untuk prosedur simulasi dan pengambilan sampel ulang yang ditetapkan, serta taraf signifikansi 0,05. Versi perangkat lunak referensi tercatat pada [`metadata/environment.json`](metadata/environment.json).

Gunakan direktori keluaran baru untuk setiap eksekusi. Secara bawaan, notebook reproduksi membuat direktori unik di `runs/` (atau `/kaggle/working/runs/` pada Kaggle). Jika mengatur `BAB10_OUTPUT`, pilih direktori kosong di luar `outputs/`. Jangan menimpa keluaran referensi.

Dari direktori utama repositori, jalankan pemeriksaan integritas:

```bash
python scripts/verify_integrity.py
```

Untuk membandingkan keluaran eksekusi baru dengan acuan:

```bash
python scripts/compare_results.py /path/ke/run
```

Ganti `/path/ke/run` dengan direktori hasil aktual. Pembandingan memperhitungkan toleransi numerik dan orientasi tanda komponen PCA.

| Status | Makna |
|---|---|
| PASS | Pemeriksaan memenuhi kriteria pembandingan. |
| FAIL | Terdapat perbedaan yang tidak memenuhi kriteria. |
| SKIP | Pemeriksaan tidak dijalankan; bukan PASS. |

R bersifat opsional untuk pembelajaran Python, tetapi diperlukan untuk pemeriksaan lintas bahasa. Tanpa `Rscript`, tabel validasi R dapat berstatus SKIP. Dua eksekusi analisis referensi di Kaggle menghasilkan 48 CSV ilmiah dan 11 PNG yang identik. Pengujian lokal notebook publik menghasilkan 46 PASS, 2 SKIP (R tidak tersedia), dan 0 FAIL terhadap 48 CSV referensi. Hasil pemeriksaan R pada analisis referensi tersedia; validasi tersebut tidak mencakup pengodean kategori dan pengambilan sampel ulang secara independen di R. Eksekusi notebook publik melalui Colab dan Kaggle belum dikonfirmasi dalam bukti validasi yang tersedia.

Lihat [bukti validasi numerik](docs/validation.md), [panduan reproduksi](docs/reproducibility.md), dan [ringkasan hasil](metadata/scientific_results_summary.json) untuk informasi lengkap. Pemeriksaan kesamaan keluaran tidak dengan sendirinya membuktikan bahwa eksekusi dilakukan secara independen.

## Sitasi

Jika menggunakan kode atau materi analisis ini dalam kegiatan akademik, cantumkan sitasi perangkat lunak dan dataset.

**Perangkat lunak**

Budiasto, J. (2026). *Applied Computational Statistics with Python and R: Student Performance* (version 1.0.0) [Computer software]. GitHub. https://github.com/maroriver/applied-statistics-student-performance/tree/fe75e56dd6ae8b2b79bac469c7432027801121cd

Tautan tersebut menunjuk pada commit referensi kode yang dapat ditelusuri. Metadata sitasi tersedia dalam [`CITATION.cff`](CITATION.cff).

**Dataset**

Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T

Tahun 2008 mengikuti sitasi resmi dataset UCI; tanggal donasinya tercatat pada 26 November 2014. Artikel asal: Cortez dan Silva (2008), *Using Data Mining to Predict Secondary School Student Performance*.

## Lisensi dan etika penggunaan

- Kode dan notebook asli repositori menggunakan [lisensi MIT](LICENSE).
- Dataset dan redistribusi data turunannya menggunakan [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) dengan atribusi kepada sumber UCI. Lihat [atribusi data](data/README.md).
- Lisensi kode tidak mencakup naskah buku, pustaka pihak ketiga, atau data UCI. Naskah buku lengkap tidak didistribusikan dalam repositori ini.

Data bersifat observasional dan berasal dari dua sekolah. Hasil analisis tidak dapat digeneralisasi secara langsung ke seluruh populasi siswa dan tidak membuktikan hubungan sebab-akibat. Materi ini ditujukan untuk pembelajaran dan penelitian, bukan untuk mengidentifikasi atau memberi peringkat kepada individu.

---

**Selamat belajar dan bereksperimen dengan statistika komputasi.**
