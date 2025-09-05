# Indicium IMDB Challenge: Data Analysis and Predictive Modeling of Movies

This repository presents the solution to a data analysis and predictive modeling challenge, focusing on a movie database. The main objective is to provide insights for decision-making regarding the production of new films, as well as to develop a model capable of predicting movie ratings on IMDB.

## 1. Project Structure

The project is organized as follows:

-   `desafio_indicium_imdb.csv`: The original dataset provided for analysis.
-   `processed_imdb_data.csv`: Pre-processed version of the dataset, with handling of missing values and data type conversions.
-   `requirements.txt`: List of all necessary Python libraries to run the project.

### Python Scripts:

-   [`src/eda_script.py`](src/eda_script.py): Performs Exploratory Data Analysis (EDA) and generates visualizations.
-   [`src/business_questions.py`](src/business_questions.py): Contains the code to answer specific business questions from the challenge.
-   [`src/model_development.py`](src/model_development.py): Script for the development, training, and evaluation of the IMDB rating predictive model.
-   [`src/predict_imdb_rating.py`](./predict_imdb_rating.py): Uses the trained model to predict the rating of a specific movie.

### Reports and Visualizations:

-   [`outputs/eda_report.pdf`](outputs/eda_report.pdf): Complete Exploratory Data Analysis report.
-   [`outputs/business_questions_report.pdf`](outputs/business_questions_report.pdf): Report with detailed answers to business questions.
-   [`models/imdb_rating_model.pkl`](models/imdb_rating_model.pkl): The trained predictive model, saved in pickle format.
-   [`outputs/numerical_distributions.png`](outputs/numerical_distributions.png): Graph showing the distribution of numerical variables.
-   [`outputs/categorical_distributions.png`](outputs/categorical_distributions.png): Graph showing the distribution of categorical variables.
-   [`outputs/correlation_heatmap.png`](outputs/correlation_heatmap.png): Heatmap of the correlation between numerical variables.

## 2. How to Install and Run the Project

Follow the steps below to set up and run the project in your local environment.

### 2.1. Prerequisites

Make sure you have **Python 3** installed on your machine.

### 2.2. Clone the Repository

```bash
git clone <REPOSITORY_URL>
cd desafio-indicium-imdb
```

### 2.3. Create and Activate a Virtual Environment (Recommended)

It is good practice to create a virtual environment to isolate project dependencies.

```bash
python3 -m venv venv
source venv/bin/activate  # For Linux/macOS
# .\venv\Scripts\activate   # For Windows (in PowerShell)
# venv\Scripts\activate.bat # For Windows (in Command Prompt)
```

### 2.4. Install Dependencies

With the virtual environment activated, install the necessary libraries:

```bash
pip install -r requirements.txt
```

### 2.5. Run Analyses and Modeling

Execute the scripts in the order presented to ensure the correct generation of processed data and the trained model.

1.  **Exploratory Data Analysis (EDA):**
    ```bash
    python3 eda_script.py
    ```
    *This script will generate the `processed_imdb_data.csv` file and the visualization graphs (`.png`).*

2.  **Answer Business Questions:**
    ```bash
    python3 business_questions.py
    ```
    *This script will print the answers directly to the console.* 

3.  **Predictive Model Development and Evaluation:**
    ```bash
    python3 model_development.py
    ```
    *This script will train the model and save it as `imdb_rating_model.pkl`.*

4.  **Predict IMDB Rating for a Specific Movie:**
    ```bash
    python3 predict_imdb_rating.py
    ```
    *This script will load the trained model and predict the rating for the movie "The Shawshank Redemption", displaying the result in the console.*

## 3. Results Summary

-   **Reports (`.pdf`):** Provide an in-depth overview of the data analysis and answers to business questions, detailing methodologies and conclusions.
-   **Graphs (`.png`):** Visualize the distributions of numerical and categorical variables, as well as present the correlations between key metrics, facilitating the understanding of patterns in the data.
-   **Predictive Model (`.pkl`):** Represents the trained Machine Learning model, ready to be used for predicting IMDB ratings for new movies.

J.R.A

