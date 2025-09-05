# Desafio Indicium IMDB: Análise de Dados e Modelagem Preditiva de Filmes

Este repositório apresenta a solução para um desafio de análise de dados e modelagem preditiva, focado em um banco de dados cinematográfico. O objetivo principal é fornecer insights para a tomada de decisão sobre a produção de novos filmes, além de desenvolver um modelo capaz de prever a nota de filmes no IMDB.

## 1. Estrutura do Projeto

O projeto está organizado da seguinte forma:

-   `desafio_indicium_imdb.csv`: O dataset original fornecido para a análise.
-   `processed_imdb_data.csv`: Versão pré-processada do dataset, com tratamento de valores ausentes e conversão de tipos de dados.
-   `requirements.txt`: Lista de todas as bibliotecas Python necessárias para executar o projeto.

### Scripts Python:

## Estrutura do Projeto

- [`src/eda_script.py`](src/eda_script.py): Script para Análise Exploratória de Dados (EDA).
- [`src/business_questions.py`](src/business_questions.py): Script para responder às perguntas de negócio.
- [`src/model_development.py`](src/model_development.py): Script para desenvolvimento do modelo preditivo.
- [`dados/desafio_indicium_imdb.csv`](dados/desafio_indicium_imdb.csv): Dataset original.


### Relatórios e Visualizações:

-   [`outputs/eda_report.pdf`](outputs/eda_report.pdf): Relatório completo da Análise Exploratória de Dados.
-   [`outputs/business_questions_report.pdf`](outputs/business_questions_report.pdf): Relatório com as respostas detalhadas às perguntas de negócio.
-   [`outputs/imdb_rating_model.pkl`](outputs/imdb_rating_model.pkl): O modelo preditivo treinado, salvo no formato pickle.
-   [`outputs/numerical_distributions.png`](outputs/numerical_distributions.png): Gráfico de distribuição das variáveis numéricas.
-   [`outputs/categorical_distributions.png`](outputs/categorical_distributions.png): Gráfico de distribuição das variáveis categóricas.
-   [`outputs/correlation_heatmap.png`](outputs/correlation_heatmap.png): Mapa de calor da correlação entre as variáveis numéricas.

## 2. Como Instalar e Executar o Projeto

Siga os passos abaixo para configurar e rodar o projeto em seu ambiente local.

### 2.1. Pré-requisitos

Certifique-se de ter o **Python 3** instalado em sua máquina.

### 2.2. Clonar o Repositório

```bash
git clone https://github.com/joalissonassis/LH_CD_JOALISSONASSIS
cd desafio-indicium-imdb
```

### 2.3. Criar e Ativar um Ambiente Virtual (Recomendado)

É uma boa prática criar um ambiente virtual para isolar as dependências do projeto.

```bash
python3 -m venv venv
source venv/bin/activate  # Para Linux/macOS
# .\venv\Scripts\activate   # Para Windows (no PowerShell)
# venv\Scripts\activate.bat # Para Windows (no Prompt de Comando)
```

### 2.4. Instalar as Dependências

Com o ambiente virtual ativado, instale as bibliotecas necessárias:

```bash
pip install -r requirements.txt
```

### 2.5. Executar as Análises e Modelagem

Execute os scripts na ordem apresentada para garantir a correta geração dos dados processados e do modelo treinado.

1.  **Análise Exploratória de Dados (EDA):**
    ```bash
    python3 eda_script.py
    ```
    *Este script irá gerar o arquivo `processed_imdb_data.csv` e os gráficos de visualização (`.png`).*

2.  **Responder às Perguntas de Negócio:**
    ```bash
    python3 business_questions.py
    ```
    *Este script irá imprimir as respostas diretamente no console.* 

3.  **Desenvolvimento e Avaliação do Modelo Preditivo:**
    ```bash
    python3 model_development.py
    ```
    *Este script irá treinar o modelo e salvá-lo como `imdb_rating_model.pkl`.*

4.  **Prever Nota do IMDB para Filme Específico:**
    ```bash
    python3 predict_imdb_rating.py
    ```
    *Este script irá carregar o modelo treinado e prever a nota para o filme "The Shawshank Redemption", exibindo o resultado no console.*

## 3. Resumo dos Resultados

-   **Relatórios (`.pdf`):** Fornecem uma visão aprofundada da análise de dados e das respostas às perguntas de negócio, detalhando metodologias e conclusões.
-   **Gráficos (`.png`):** Visualizam as distribuições das variáveis numéricas e categóricas, além de apresentar as correlações entre as principais métricas, facilitando a compreensão dos padrões nos dados.
-   **Modelo Preditivo (`.pkl`):** Representa o modelo de Machine Learning treinado, pronto para ser utilizado na previsão de notas IMDB para novos filmes.

J.R.A


