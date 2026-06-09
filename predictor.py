import joblib
import pandas as pd

def load_model():
    model = joblib.load('model/model.pkl')
    encoders = joblib.load('model/encoders.pkl')
    return model, encoders

def preprocess(data: dict):
    df = pd.DataFrame([data])
    model, encoders = load_model()
    cat_cols = ['Kecamatan', 'Sertifikat', 'Kondisi Properti', 'Kondisi Perabotan']
    for col in cat_cols:
        if col in df.columns:
            le = encoders[col]
            df[col] = df[col].map(lambda x: le.transform([x])[0] if x in le.classes_ else -1)
    return df

def predict(data: dict):
    try:
        required = ['Kecamatan', 'Kamar Tidur', 'Kamar Mandi', 'Luas Tanah',
                    'Luas Bangunan', 'Sertifikat', 'Daya Listrik',
                    'Jumlah Lantai', 'Kondisi Properti', 'Kondisi Perabotan']

        for field in required:
            if field not in data:
                return {"error": f"Field '{field}' tidak boleh kosong"}

        model, _ = load_model()
        df = preprocess(data)
        hasil = model.predict(df)[0]

        return {
            "prediksi_harga": int(hasil),
            "prediksi_harga_format": f"Rp {int(hasil):,}".replace(",", ".")
        }
    except ValueError as e:
        return {"error": f"Tipe data salah: {str(e)}"}
    except Exception as e:
        return {"error": f"Terjadi kesalahan: {str(e)}"}