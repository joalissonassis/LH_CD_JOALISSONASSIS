import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ler arquivo CSV
df = pd.read_csv("../dados/desafio_indicium_imdb.csv")
# df = pd.read_csv("../dados/desafio_indicium_imdb.csv")

# converter 'Gross' para número
df["Gross"] = df["Gross"].str.replace(",", "").astype(float)

# converter 'Runtime' para minutos
df["Runtime"] = df["Runtime"].str.replace(" min", "").astype(int)

# converter 'Released_Year' para número
df["Released_Year"] = pd.to_numeric(df["Released_Year"], errors="coerce")

# preencher valores ausentes
df["Certificate"] = df["Certificate"].fillna("Unknown")
df["Meta_score"] = df["Meta_score"].fillna(df["Meta_score"].median())
df["Gross"] = df["Gross"].fillna(df["Gross"].median())
df["Released_Year"] = df["Released_Year"].fillna(df["Released_Year"].median())

# salvar CSV processado
df.to_csv("../dados/processed_imdb_data.csv", index=False)

# estilo dos gráficos
sns.set_style("ticks")

# gráficos de variáveis numéricas
plt.figure(figsize=(15, 10))

plt.subplot(2, 3, 1)
sns.histplot(df["IMDB_Rating"], kde=True)
plt.title("Nota IMDB")

plt.subplot(2, 3, 2)
sns.histplot(df["Meta_score"], kde=True)
plt.title("Meta Score")

plt.subplot(2, 3, 3)
sns.histplot(df["No_of_Votes"], kde=True)
plt.title("Número de Votos")

plt.subplot(2, 3, 4)
sns.histplot(df["Gross"], kde=True)
plt.title("Faturamento")

plt.subplot(2, 3, 5)
sns.histplot(df["Runtime"], kde=True)
plt.title("Duração")

plt.tight_layout()
plt.savefig("../outputs/11numerical_distributions.png")
plt.close()

# gráficos de variáveis categóricas
plt.figure(figsize=(15, 10))

plt.subplot(1, 2, 1)
sns.countplot(y="Certificate", data=df, order=df["Certificate"].value_counts().index)
plt.title("Filmes por Classificação Etária")

plt.subplot(1, 2, 2)
sns.countplot(y="Genre", data=df, order=df["Genre"].value_counts().index)
plt.title("Filmes por Gênero")

plt.tight_layout()
plt.savefig("../outputs/11categorical_distributions.png")
plt.close()

# mapa de calor das correlações
plt.figure(figsize=(12, 8))
correlation_matrix = df[["IMDB_Rating", "Meta_score", "No_of_Votes", "Gross", "Runtime"]].corr()
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlação entre Variáveis Numéricas")
plt.savefig("../outputs/11correlation_heatmap.png")
plt.close()
