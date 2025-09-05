import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
import joblib

# lendo o arquivo com os dados dos filmes
df = pd.read_csv("../dados/processed_imdb_data.csv")

# X = colunas que vão ser usadas pra prever
# y = a nota do imdb que a gente quer prever
X = df.drop(["Unnamed: 0", "Series_Title", "IMDB_Rating", "Overview"], axis=1)
y = df["IMDB_Rating"]

# pegando quais colunas são números e quais são texto
numerical_cols = X.select_dtypes(include=np.number).columns.tolist()
categorical_cols = X.select_dtypes(include=['object']).columns.tolist()

# normalizar os números (deixar tudo na mesma escala)
numerical_transformer = StandardScaler()

# transformar texto em número (ex: gênero, diretor etc)
categorical_transformer = OneHotEncoder(handle_unknown='ignore')

# aplicar os dois transformadores nas colunas certas
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numerical_transformer, numerical_cols),
        ('cat', categorical_transformer, categorical_cols)
    ])

# pipeline = prepara os dados + aplica a regressão linear
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', LinearRegression())
])

# dividir dados em treino (80%) e teste (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# treinar o modelo com os dados de treino
model.fit(X_train, y_train)

# prever as notas do conjunto de teste
y_pred = model.predict(X_test)

# avaliar o modelo -> ver se ele foi bom
mse = mean_squared_error(y_test, y_pred)  # erro médio
r2 = r2_score(y_test, y_pred)  # quão perto tá do real

print(f"\nMean Squared Error (MSE): {mse:.4f}")
print(f"R-squared (R2): {r2:.4f}")

# salvar o modelo pronto pra usar depois
joblib.dump(model, '../models/imdb_rating_model.pkl')
print("Modelo salvo como imdb_rating_model.pkl")

# E se esse código rodar de primeira, já merece um Oscar kkk 🎬
