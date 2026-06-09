from fastapi import FastAPI
from pydantic import BaseModel
import predictor

app = FastAPI(title="API Prediksi Harga Rumah Surabaya")

class InputRumah(BaseModel):
    Kecamatan: str
    Kamar_Tidur: int
    Kamar_Mandi: int
    Luas_Tanah: int
    Luas_Bangunan: int
    Sertifikat: str
    Daya_Listrik: float
    Jumlah_Lantai: float
    Kondisi_Properti: str
    Kondisi_Perabotan: str

@app.get("/")
def root():
    return {"message": "API Prediksi Harga Rumah Surabaya aktif!"}

@app.post("/predict")
def predict(data: InputRumah):
    input_dict = {
        "Kecamatan": data.Kecamatan,
        "Kamar Tidur": data.Kamar_Tidur,
        "Kamar Mandi": data.Kamar_Mandi,
        "Luas Tanah": data.Luas_Tanah,
        "Luas Bangunan": data.Luas_Bangunan,
        "Sertifikat": data.Sertifikat,
        "Daya Listrik": data.Daya_Listrik,
        "Jumlah Lantai": data.Jumlah_Lantai,
        "Kondisi Properti": data.Kondisi_Properti,
        "Kondisi Perabotan": data.Kondisi_Perabotan
    }
    return predictor.predict(input_dict)