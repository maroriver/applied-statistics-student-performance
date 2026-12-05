# Statistika Komputasi dengan Python dan R

Repositori pendamping Bab 10, **Statistika Terapan untuk Analisis Data: Konsep, Metode, dan Implementasi** — Jarot Budiasto.

**Edisi kode 1.0.0** · UCI Student Performance · analisis referensi 1.0.2

Studi kasus pendidikan ini mempertemukan estimasi analitis, simulasi, resampling, inferensi, regresi dan analisis multivariat. Tujuannya memahami metode statistik, bukan mengejar akurasi prediksi tertinggi.

## Mulai dari sini

| Materi | Untuk siapa | Isi |
|---|---|---|
| [Notebook pembelajaran](notebooks/01_student_performance_tutorial.ipynb) | Mahasiswa dan pembaca | Konsep, kode ringkas, latihan dan interpretasi. |
| [Notebook reproduksi lengkap](notebooks/02_reproducible_statistical_analysis.ipynb) | Dosen dan peneliti | Analisis lengkap, 10.000 replikasi, diagnostik, sensitivitas, validasi Python–R, ekspor dan pembandingan. |
| [Panduan reproduksi](docs/reproducibility.md) | Semua pembaca | Instalasi, Colab, Kaggle, Jupyter, cara membaca laporan. |
| [Pemetaan tabel dan gambar](docs/chapter_mapping.md) | Semua pembaca | Hubungan keluaran dengan penomoran buku. |

### Google Colab

Setelah repositori tersedia pada alamat publik yang direncanakan, tombol berikut membuka notebook. Jika alamat repositori berbeda, sesuaikan URL tombol dan perintah clone.

[![Buka notebook pembelajaran di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maroriver/applied-statistics-student-performance/blob/main/notebooks/01_student_performance_tutorial.ipynb)

[![Buka notebook reproduksi di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maroriver/applied-statistics-student-performance/blob/main/notebooks/02_reproducible_statistical_analysis.ipynb)

Untuk reproduksi lengkap beserta tabel pembanding, clone repositori terlebih dahulu di Colab dan tetapkan `BAB10_REPO_ROOT` sesuai panduan. Tanpa salinan repositori, notebook dapat mencoba mengunduh dataset dari UCI; pembandingan keluaran referensi tidak dilakukan jika tabel referensi tidak tersedia.

### Jupyter lokal

Unduh ZIP repositori atau clone setelah tersedia, lalu buka terminal di direktori repositori:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

Buka salah satu notebook, pilih kernel Python yang sesuai, lalu Restart Kernel and Run All. CPU cukup. Untuk validasi lintas bahasa, instal R sehingga `Rscript` tersedia pada PATH.

### Kaggle

Unggah direktori repositori sebagai Kaggle Dataset (atau tambahkan CSV sumber dan tabel referensi secara terpisah). Import notebook dari `notebooks/`. Accelerator: None. Gunakan Internet hanya jika dataset lokal tidak tersedia. Baca panduan untuk konfigurasi jalur.

## Dataset dan metode

Dataset [UCI Student Performance](https://doi.org/10.24432/C5TG7T) berisi dua mata pelajaran dari dua sekolah Portugal. Analisis utama memakai 649 observasi Bahasa Portugis; 395 observasi Matematika merupakan pembanding sensitivitas, bukan validasi eksternal independen. CSV asli tidak diubah. Atribusi dan lisensi dijelaskan dalam [data/README.md](data/README.md).

Metode meliputi EDA, distribusi sampling, Monte Carlo, Bootstrap percentile/BCa, Jackknife, studentized permutation test, optimasi numerik, Welch t-test, paired t-test, Welch ANOVA, korelasi, regresi OLS/HC3, uji nonparametrik, PCA, VIF/GVIF dan analisis sensitivitas. Lihat [metode](docs/statistical_methods.md) dan [keterbatasan](docs/limitations.md).

## Hasil referensi

| Indikator | Nilai |
|---|---:|
| Mean G3 | 11,9060 |
| CI 95% analitis | [11,6570; 12,1550] |
| Bootstrap SE | 0,1253 |
| Permutation p-value | 0,001200 |
| R² Model A | 0,3203 |
| R² Model B | 0,8547 |
| PCA PC1 + PC2 | 75,43% |

![Distribusi nilai akhir](outputs/figures/F04_grade_distribution.png)

`outputs/` menyimpan hasil empiris referensi, bukan hasil sintetis. File baru disimpan ke direktori `runs/` atau jalur `BAB10_OUTPUT` (harus kosong). Jangan menimpa `outputs/`.

## Validasi dan sitasi

- Verifikasi integritas distribusi: `python scripts/verify_integrity.py`.
- Bandingkan hasil eksekusi baru: `python scripts/compare_results.py /path/ke/run`.
- Pembandingan numerik memperhitungkan tanda PCA. SKIP berarti tidak dijalankan; bukan PASS. Perbedaan perangkat lunak dapat menyebabkan perbedaan hasil kecil.
- [Bukti validasi paket](docs/validation.md) dan [metadata hasil](metadata/scientific_results_summary.json).
- Sitasi kode: lihat [CITATION.cff](CITATION.cff). Sitasi data: Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T. Sumber ini merupakan sitasi resmi pada halaman UCI; tanggal donasi yang tercatat adalah 26 November 2014. Artikel asal: Cortez dan Silva (2008), *Using Data Mining to Predict Secondary School Student Performance*.

## Lisensi dan etika

Kode dan notebook asli repositori: MIT (lihat [LICENSE](LICENSE)); dataset dan redistribusi data turunannya: CC BY 4.0 dengan atribusi UCI. Lisensi kode tidak mencakup karya buku, pustaka pihak ketiga, atau data UCI. Hasil observasional tidak digunakan untuk klaim kausal, pemeringkatan siswa, atau identifikasi individu. Materi buku lengkap tidak didistribusikan di repositori ini.
