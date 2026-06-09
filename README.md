# API Prediksi Harga Rumah Surabaya

Dibuat oleh: Fira Adelia Septa (103102430002) & Yoan Natasha Agustin S. (103102430001) 
Mata Kuliah: Praktikum Perancangan Aplikasi Sains Data

## Deskripsi
Web Service berbasis FastAPI untuk memprediksi harga rumah di Surabaya menggunakan model Machine Learning (Random Forest).

## Instalasi

1. Clone atau download project ini
2. Install dependensi:
```bash
pip install -r requirements.txt
```

## Menjalankan Server
```bash
uvicorn main:app --reload
```
Server berjalan di: http://127.0.0.1:8000

## Endpoint

### GET /
Cek status API.

### POST /predict
Memprediksi harga rumah berdasarkan input JSON.

**Contoh Request:**
```json
{
  "Kecamatan": "wonokromo",
  "Kamar_Tidur": 3,
  "Kamar_Mandi": 2,
  "Luas_Tanah": 45,
  "Luas_Bangunan": 70,
  "Sertifikat": "SHM - Sertifikat Hak Milik",
  "Daya_Listrik": 1300,
  "Jumlah_Lantai": 2,
  "Kondisi_Properti": "Baru",
  "Kondisi_Perabotan": "Unfurnished"
}
```

**Contoh Response Sukses:**
```json
{
  "prediksi_harga": 1196320000,
  "prediksi_harga_format": "Rp 1.196.320.000"
}
```

**Contoh Response Error:**
```json
{
  "error": "Field 'Kecamatan' tidak boleh kosong"
}
```