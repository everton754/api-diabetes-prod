# app/main.py
from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

# Carrega o modelo treinado
with open('models/diabetes_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Inicializa a aplicação FastAPI
app = FastAPI(
    title="Diabetes Progression Predictor",
    description="API para prever progressão de diabetes",
    version="1.0.0"
)

# Define o schema de entrada usando Pydantic
class DiabetesFeatures(BaseModel):
    age: float
    sex: float
    bmi: float
    bp: float
    s1: float
    s2: float
    s3: float
    s4: float
    s5: float
    s6: float

    class Config:
        json_schema_extra = {
            "example": {
                "age": 0.05,
                "sex": 0.05,
                "bmi": 0.06,
                "bp": 0.02,
                "s1": -0.04,
                "s2": -0.03,
                "s3": -0.00,
                "s4": -0.00,
                "s5": 0.01,
                "s6": -0.03
            }
        }

# Rota raiz
@app.get("/")
def read_root():
    return {
        "message": "Bem-vindo à API de Predição de Diabetes!",
        "endpoints": {
            "/predict": "POST - Fazer predição",
            "/health": "GET - Verificar status da API",
            "/docs": "GET - Documentação interativa"
        }
    }

# Rota de health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": model is not None}

# Rota de predição
@app.post("/predict")
def predict(features: DiabetesFeatures):
    # Converte os dados de entrada em array numpy
    data = np.array([[
        features.age, features.sex, features.bmi, features.bp,
        features.s1, features.s2, features.s3, features.s4,
        features.s5, features.s6
    ]])
    
    # Faz a predição
    prediction = model.predict(data)
    
    return {
        "prediction": float(prediction[0]),
        "message": "Predição realizada com sucesso!"
    }