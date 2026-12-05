# UCI Student Performance

Source: https://archive.ics.uci.edu/dataset/320/student-performance

Official citation as displayed by UCI: Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T. Donated 26 November 2014. Original study: Cortez, P. and Silva, A. M. G. (2008), *Using Data Mining to Predict Secondary School Student Performance*.

License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). UCI permits sharing and adaptation with credit. The MIT license of this repository does not replace the dataset license. `student-por.csv` and `student-mat.csv` are unmodified copies from the UCI source archive; the dictionary summarizes observed/accepted coding. `outputs/data/processed/student_por_analysis.csv` adds `grade_change = G3 − G1`; this derived file retains attribution. Other tables and figures document analysis, not additional original student records.

| File | Observations | Role |
|---|---:|---|
| student-por.csv | 649 | Main analysis |
| student-mat.csv | 395 | Cross-subject sensitivity |

Both CSVs have 33 columns with semicolon separators. The original UCI documentation (`student.txt`) records 382 overlapping students; do not append rows and treat them as independent pupils. `studytime` is an ordinal category, and `failures` uses coded levels, not unrestricted counts. G3 is a bounded integer score. No attempt at re-identification is appropriate.

Source download provenance and checksums are in `metadata/provenance.json`; the distributed data match the reference analysis byte for byte.
