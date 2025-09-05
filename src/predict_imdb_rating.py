import pandas as pd
import joblib
import numpy as np

# carrega o modelo que já foi treinado
model = joblib.load("../models/imdb_rating_model.pkl")

# lê o arquivo com os dados processados
df = pd.read_csv("../dados/processed_imdb_data.csv")

# pega as colunas de entrada (X) sem a nota do imdb e outras coisas
X = df.drop(["Unnamed: 0", "Series_Title", "IMDB_Rating", "Overview"], axis=1)

# dados de um filme novo pra testar
new_movie_data = {
    'Series_Title': 'The Shawshank Redemption',
    'Released_Year': '1994',
    'Certificate': 'A',
    'Runtime': '142 min',
    'Genre': 'Drama',
    'Overview': 'Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.',
    'Meta_score': 80.0,
    'Director': 'Frank Darabont',
    'Star1': 'Tim Robbins',
    'Star2': 'Morgan Freeman',
    'Star3': 'Bob Gunton',
    'Star4': 'William Sadler',
    'No_of_Votes': 2343110,
    'Gross': '28,341,469'
}

# transforma o dicionário em dataframe
new_movie_df = pd.DataFrame([new_movie_data])

# arrumando os dados (igual foi feito no treino)
new_movie_df["Gross"] = new_movie_df["Gross"].str.replace(",", "").astype(float)  # tira vírgula e vira número
new_movie_df["Runtime"] = new_movie_df["Runtime"].str.replace(" min", "").astype(int)  # pega só o número dos minutos
new_movie_df["Released_Year"] = pd.to_numeric(new_movie_df["Released_Year"], errors="coerce")  # transforma ano em número

# se tiver valor vazio, preenche
new_movie_df["Certificate"] = new_movie_df["Certificate"].fillna("Unknown")
new_movie_df["Meta_score"] = new_movie_df["Meta_score"].fillna(df["Meta_score"].median())
new_movie_df["Gross"] = new_movie_df["Gross"].fillna(df["Gross"].median())
new_movie_df["Released_Year"] = new_movie_df["Released_Year"].fillna(df["Released_Year"].median())

# deixa as colunas na mesma ordem que X
new_movie_processed = new_movie_df[X.columns]

# faz a previsão
predicted_rating = model.predict(new_movie_processed)[0]

# mostra a nota prevista
print(f"A nota do IMDB prevista para o filme '{new_movie_data['Series_Title']}' é: {predicted_rating:.2f}")

# se esse código rodar sem erro, já merece 5 estrelas no IMDB :)
