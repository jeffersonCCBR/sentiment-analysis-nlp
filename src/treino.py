import pandas as pd
import joblib
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from preprocessamento import limpar_dados

def treinar_modelo(caminho_csv):

    df = pd.read_csv(caminho_csv)

    df['texto_limpo'] = df['texto'].apply(limpar_dados)
    df['sentimento_label'] = df['sentimento'].map({'positivo': 1, 'negativo': 0})

    X = df['texto_limpo']
    y = df['sentimento_label']

    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('logreg', LogisticRegression(solver='liblinear'))
    ])

    parametros = {
        'tfidf__ngram_range': [(1, 1), (1, 2)],
        'logreg__C': [1, 10, 100]
    }

    grid = GridSearchCV(pipeline, parametros, cv=5, n_jobs=-1)
    grid.fit(X_treino, y_treino)

    joblib.dump(grid.best_estimator_, '../models/modelo_sentimento.pkl')

    print("Modelo treinado e salvo com sucesso!")
