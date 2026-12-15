# Duplicate Charge Finder

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/fiqirealme52-max/DuplicateChargeFinder/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/fiqirealme52-max/DuplicateChargeFinder/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entri ini berisi satu formula `QUERY` Google Sheets yang menemukan pasangan vendor dan nominal yang ditagih dua kali atau lebih, lengkap dengan jumlah kemunculan dan total uang yang berisiko dobel bayar. Formula ditempel di satu sel di samping tabel invoice dan hasilnya tumpah sendiri, jadi pemeriksaan sebelum payment run tidak perlu lagi menelusuri ratusan baris satu per satu. Checklist di akhir entri menutup jebakan umum seperti nominal berupa teks, spasi berlebih pada nama vendor, dan tagihan berulang yang memang sah.

## Cara menjalankan

```bash
python3 main.py
```

Program menulis teks entri ke `/output/entry.txt`. Jika direktori `/output` tidak bisa dibuat atau ditulis, program otomatis memakai fallback `./entry.txt` di direktori kerja saat ini.
