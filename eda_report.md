# Relatório de Análise Exploratória de Dados (EDA)

## 1. Introdução

Este relatório apresenta a Análise Exploratória de Dados (EDA) do dataset cinematográfico fornecido pela PProductions. O objetivo é entender as características dos dados, identificar padrões, anomalias e gerar insights iniciais que possam guiar a tomada de decisão sobre o próximo filme a ser desenvolvido.

## 2. Visão Geral dos Dados

O dataset contém 999 entradas e 16 colunas, incluindo informações como título do filme, ano de lançamento, classificação etária, duração, gênero, nota IMDB, meta score, diretor, elenco, número de votos e faturamento. As colunas `Certificate`, `Meta_score`, `Gross` e `Released_Year` apresentavam valores ausentes, que foram tratados com preenchimento (fillna) para `Certificate` e `Released_Year` e mediana para `Meta_score` e `Gross`.

## 3. Análise de Variáveis Numéricas

As distribuições das variáveis numéricas (`IMDB_Rating`, `Meta_score`, `No_of_Votes`, `Gross`, `Runtime`) foram analisadas. Observa-se que:

- **IMDB_Rating:** A maioria dos filmes possui notas entre 7.5 e 8.5, com uma distribuição ligeiramente inclinada para a direita, indicando que há mais filmes com notas mais altas do que mais baixas.
- **Meta_score:** Similar ao IMDB_Rating, a distribuição do Meta_score também se concentra em valores mais altos, sugerindo que os filmes no dataset são, em geral, bem avaliados pela crítica.
- **No_of_Votes:** A distribuição do número de votos é bastante assimétrica, com a maioria dos filmes tendo um número menor de votos e alguns poucos filmes com um volume muito alto de votos, indicando filmes muito populares.
- **Gross:** O faturamento também apresenta uma distribuição assimétrica, com a maioria dos filmes com faturamentos menores e alguns blockbusters com faturamentos muito elevados.
- **Runtime:** A duração dos filmes varia, com a maioria concentrada entre 100 e 150 minutos.

![Distribuição de Variáveis Numéricas](outputs/numerical_distributions.png)

## 4. Análise de Variáveis Categóricas

As distribuições das variáveis categóricas (`Certificate`, `Genre`) foram analisadas:

- **Certificate:** A classificação etária mais comum é 'U' (Universal), seguida por 'A' (Adultos) e 'UA' (Universal Adultos). A presença de 'Unknown' indica filmes sem classificação específica, o que pode ser um ponto a ser considerado em análises futuras.
- **Genre:** Os gêneros mais frequentes são Drama, Action e Comedy, o que é esperado para um dataset de filmes populares.

![Distribuição de Variáveis Categóricas](outputs/categorical_distributions.png)

## 5. Análise de Correlação

O mapa de calor da correlação entre as variáveis numéricas revela algumas relações importantes:

- **IMDB_Rating e Meta_score:** Há uma correlação positiva moderada entre a nota do IMDB e o Meta_score, o que é esperado, pois ambos medem a qualidade do filme, um pela audiência e outro pela crítica.
- **IMDB_Rating e No_of_Votes:** Existe uma correlação positiva entre a nota do IMDB e o número de votos, sugerindo que filmes com notas mais altas tendem a atrair mais votos, o que pode indicar maior popularidade.
- **Gross e No_of_Votes:** Há uma forte correlação positiva entre o faturamento e o número de votos, o que é intuitivo, pois filmes com maior faturamento geralmente são mais assistidos e, consequentemente, recebem mais votos.
- **Runtime e IMDB_Rating/Meta_score:** A duração do filme parece ter uma correlação fraca com a nota do IMDB e o Meta_score.

![Mapa de Calor da Correlação](outputs/correlation_heatmap.png)

## 6. Hipóteses e Insights Iniciais

Com base nesta EDA, algumas hipóteses e insights iniciais podem ser formulados:

- **Popularidade e Qualidade:** Filmes com alta nota no IMDB e Meta_score tendem a ter maior número de votos e, consequentemente, maior faturamento. Isso sugere que a qualidade percebida (pela crítica e público) impulsiona a popularidade e o sucesso financeiro.
- **Gêneros Dominantes:** Drama, Ação e Comédia são os gêneros mais representados no dataset. Investir nesses gêneros pode ser uma aposta mais segura para a PProductions, dado o histórico de sucesso.
- **Impacto da Duração:** A duração do filme não parece ser um fator determinante para a nota ou faturamento, o que dá flexibilidade na produção.
- **Classificação Etária:** A maioria dos filmes é classificada como 'U', indicando um público amplo. Filmes com classificação 'A' também são relevantes, mas podem ter um público mais restrito.
- **Potencial de Blockbuster:** Filmes com alto número de votos e faturamento podem ser identificados como blockbusters. A análise desses filmes pode revelar características comuns que a PProductions pode replicar.


J.R.A