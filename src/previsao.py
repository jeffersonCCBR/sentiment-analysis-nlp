import joblib
from preprocessamento import limpar_dados

modelo = joblib.load('../models/modelo_sentimento.pkl')

def prever(texto):

    texto_limpo = limpar_dados(texto)
    pred = modelo.predict([texto_limpo])[0]

    return "Positivo" if pred == 1 else "Negativo"