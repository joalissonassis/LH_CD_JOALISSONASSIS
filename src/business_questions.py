import pandas as pd

df = pd.read_csv("../dados/processed_imdb_data.csv")

# Pergunta a: Recomendar filme com melhor nota e muitos votos
recommended_movie = df.sort_values(by=["IMDB_Rating", "No_of_Votes"], ascending=[False, False]).iloc[0]
print("\nRecomendação: {} (IMDB Rating: {}, Votos: {})".format(
    recommended_movie["Series_Title"],
    recommended_movie["IMDB_Rating"],
    recommended_movie["No_of_Votes"]
))

# Pergunta b: Fatores ligados ao faturamento (correlação + top 10)
print("\nCorrelação com Gross:")
print(df[["Gross", "IMDB_Rating", "No_of_Votes", "Runtime"]].corr()["Gross"])

top_grossing_movies = df.sort_values(by="Gross", ascending=False).head(10)
print("\nTop 10 Filmes com Maior Faturamento:")
print(top_grossing_movies[["Series_Title", "Gross", "IMDB_Rating", "No_of_Votes", "Genre", "Director"]])

# Pergunta c: Overview -> insights de texto (NLP)
print("\nInsights da coluna Overview:")
print("A Overview traz sinopses. Com NLP é possível extrair palavras-chave e temas que sugerem gêneros.")
print("Ex: palavras como 'crime' ou 'detetive' indicam 'Crime/açao'. Para algo robusto, precisa de modelos NLP "
      "treinados.")