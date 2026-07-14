# A Comprehensive Measure of Well-Being (HDI Predictor)

## Project Overview
This project is a Flask-based web application designed to calculate and predict a country's **Human Development Index (HDI)** based on four core socioeconomic indicators. 

Originally designed as a Machine Learning classification project, the backend has been upgraded to utilize the **official, deterministic UNDP (United Nations Development Programme) mathematical formulas**. The application processes the inputted indicators, caps them to official goalposts to ensure mathematical robustness, and calculates the exact HDI score and official development tier (Very High, High, Medium, or Low).

## Features
- **Accurate UNDP Calculations:** Implements the official geometric mean formula across Health, Education, and Income indices.
- **Dynamic Web Interface:** A sleek, flat-design UI built with HTML, CSS, and Flask, providing an intuitive user experience.
- **Data Visualization & EDA:** Includes an Exploratory Data Analysis (EDA) pipeline (`eda.py`) utilizing `Matplotlib` and `Seaborn` to visualize dataset distributions, feature relationships, and correlation heatmaps.
- **Synthetic Dataset Generation:** A custom script (`generate_dataset.py`) mathematically generates a robust dataset of 500 samples accurately reflecting the UNDP formulas.
- **Downloadable Data:** Users can directly download the generated `.csv` dataset from the web dashboard.

## System Requirements
- Python 3.x
- Flask
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Getting Started

1. **Install Dependencies:**
   Ensure you have all required libraries installed. You can install them via the `requirements.txt` file.
   ```bash
   pip install -r requirements.txt
   ```

2. **(Optional) Generate Dataset and Plots:**
   If you wish to regenerate the dataset and the EDA visualizations from scratch:
   ```bash
   python generate_dataset.py
   python eda.py
   ```

3. **Run the Application:**
   Start the Flask web server:
   ```bash
   python app.py
   ```

4. **Access the Dashboard:**
   Open your web browser and navigate to `http://127.0.0.1:5000` to interact with the application.

## Indicator Inputs
- **Life Expectancy:** Average lifespan in years.
- **Mean Years of Schooling:** Average education level for adults.
- **Expected Years of Schooling:** Expected duration of education for children.
- **GNI Per Capita (INR):** Gross National Income per capita. (The app automatically handles the PPP USD conversion).
