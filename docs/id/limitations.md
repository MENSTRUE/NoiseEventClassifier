# Batasan, risiko, dan klaim yang dilarang

| Area | Fakta | Batasan |
|---|---|---|
| Metode | PANNs CNN14 pretrained frozen, dua MLP head baru | **Bukan** end-to-end fine-tuning; **bukan** CNN14 scratch |
| Hasil | Urban 85,3047%, ESC 90% held-out | Exploratory test, **bukan** full 10/5-fold CV dan bukan audio eksternal |
| Split | Source-group embargo 79 Urban dan 2 ESC | Fold dimodifikasi, jangan klaim protokol benchmark resmi |
| Confidence | Softmax Top-5 | Belum dikalibrasi, bukan probabilitas reliabilitas atau safety confidence |
| Aplikasi | API lokal + frontend ada | Tidak ada deployment publik, autentikasi, rate limit, security audit |
| Dataset | Metadata dan WAV terverifikasi di log Kaggle | Lisensi nonkomersial; raw data tidak di repo; versi/backup kedua belum dicatat |
| Model | Checksum 3 checkpoint di registry | Checkpoint binary absent dari GitHub; backup kedua tidak terbukti |
| Reproducibility | Notebook dan reports tersedia | Windows clean-room rerun belum dilakukan |
| Hygiene | `frontend/node_modules` dan `frontend/dist` muncul di Git tree | Harus dikeluarkan dari tracking dalam maintenance terpisah |
| License | File `LICENSE` berisi placeholder | Tidak boleh mengklaim MIT atau open-source license sudah granted |

Prioritas mitigasi: backup checkpoint dua lokasi + uji restore; audit lisensi dan source clip; uji clean-room; cross-validation; uji domain shift dan calibration; Security review sebelum rilis publik.
