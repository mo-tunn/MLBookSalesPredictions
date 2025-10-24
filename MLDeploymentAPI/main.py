import pandas as pd
import joblib
import json
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles # HTML/CSS/JS için
from pydantic import BaseModel
from typing import Dict, Any

# --- Uygulama Başlatma ---
app = FastAPI(
    title="Kitap Satış Tahmin API",
    description="Gradient Boosting kullanarak kitap satışlarını tahmin eden bir API.",
    version="1.0"
)

# --- Model ve Ön İşlemcileri Yükleme ---
# Bu dosyaların main.py ile aynı dizinde olduğundan emin olun
# (veya train_model.py'yi çalıştırdığınızdan)
try:
    model = joblib.load("gbr_model.joblib")
    scaler = joblib.load("scaler.joblib")
    model_features = json.load(open("model_features.json"))
except FileNotFoundError:
    print("HATA: Model dosyaları (gbr_model.joblib, scaler.joblib, model_features.json) bulunamadı.")
    print("Lütfen önce 'train_model.py' betiğini çalıştırın.")
    model = None # Hata durumunda modeli None yap

# Pydantic modeli yerine esnek bir dictionary kabul edeceğiz
# Bu sayede 30+ özelliği tek tek yazmamıza gerek kalmaz
class PredictionInput(BaseModel):
    features: Dict[str, Any]


# --- API Endpoint'leri ---

@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    """Ana frontend (index.html) sayfasını sunar."""
    try:
        with open("index.html", "r", encoding="utf-8") as f:
            html_content = f.read()
        return HTMLResponse(content=html_content, status_code=200)
    except FileNotFoundError:
        return JSONResponse(
            content={"error": "index.html bulunamadı."}, 
            status_code=404
        )

@app.get("/features", response_class=JSONResponse)
async def get_features():
    """Modelin ihtiyaç duyduğu özelliklerin (feature) listesini döner."""
    if not model_features:
        return JSONResponse(
            content={"error": "Model özellikleri bulunamadı."}, 
            status_code=404
        )
    return JSONResponse(content={"features": model_features})


@app.post("/predict", response_class=JSONResponse)
async def predict_sales(input_data: PredictionInput):
    """
    Gelen özellikleri (features) alıp satış tahmini yapar.
    Veri, scaler'dan geçirildikten sonra modele verilir.
    """
    if not model or not scaler:
         return JSONResponse(
            content={"error": "Model veya Scaler yüklenemedi."}, 
            status_code=500
        )
        
    try:
        # 1. Gelen veriyi (dict) modelin beklediği sırayla bir DataFrame'e dönüştür
        # Gelen veriyi DataFrame'e 1 satır olarak aktar
        # `model_features` listesi doğru sırayı garanti eder
        input_df = pd.DataFrame([input_data.features])
        input_df = input_df[model_features] # Doğru kolon sırası
        
        # 2. Veriyi normalize et
        # ÖNEMLİ: Scaler'a .transform() denir, .fit() DEĞİL!
        scaled_df = scaler.transform(input_df)
        
        # 3. Tahmin yap
        prediction = model.predict(scaled_df)
        
        # Tahmin (NumPy array) sonucunu standart bir float'a çevir
        predicted_sales = float(prediction[0])

        return JSONResponse(content={"tahmin_edilen_satis": predicted_sales})

    except KeyError as e:
        return JSONResponse(
            content={"error": f"Eksik özellik (feature) saptandı: {e}"}, 
            status_code=400
        )
    except Exception as e:
        return JSONResponse(
            content={"error": f"Tahmin sırasında bir hata oluştu: {str(e)}"}, 
            status_code=500
        )

# Uygulamayı 'uvicorn main:app --reload' komutuyla çalıştırın