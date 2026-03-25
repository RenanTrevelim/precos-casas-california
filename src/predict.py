import joblib
import pandas as pd
import xgboost as xgb

preprocessador = joblib.load("models/preprocessamento.pkl")
modelo = joblib.load("models/modelo_xgboost.pkl")

COL_ENTRADA = ['idade_media_casa', 'total_comodos','total_quartos', 'populacao', 'numero_domicilios', 'renda_media', 'proximidade_oceano', 'latitude', 'longitude']

COL_FINAL = ['idade_media_casa', 'total_comodos','total_quartos', 'populacao', 'numero_domicilios', 'renda_media',
             'proximidade_oceano_1H OCEAN', 'proximidade_oceano_INLAND', 'proximidade_oceano_ISLAND','proximidade_oceano_NEAR BAY',
             'proximidade_oceano_NEAR OCEAN', 'latitude', 'longitude']

def predict(dados):
    
    df = pd.DataFrame(dados)
    df = df[COL_ENTRADA]

    df_transformado = preprocessador.transform(df)

    df_transformado = pd.DataFrame(df_transformado, columns=COL_FINAL)

    dmatrix = xgb.DMatrix(df_transformado, feature_names=COL_FINAL)

    previsao = modelo.predict(dmatrix)

    return previsao