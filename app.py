from flask import Flask, render_template, request, send_file
import numpy as np
import math

app = Flask(__name__)

def calculate_hdi(life_expectancy, mean_schooling, expected_schooling, gni_inr):
    # 1. Convert INR to PPP USD
    gni_ppp = gni_inr / 23.0
    
    # Cap values at goalposts to avoid math errors (e.g., negative logs or > 1 index)
    gni_ppp = max(100, min(gni_ppp, 75000))
    life_expectancy = max(20, min(life_expectancy, 85))
    mean_schooling = max(0, min(mean_schooling, 15))
    expected_schooling = max(0, min(expected_schooling, 18))
    
    # 2. Calculate dimension indices
    health_index = (life_expectancy - 20) / (85 - 20)
    education_index = ((mean_schooling / 15) + (expected_schooling / 18)) / 2
    income_index = (math.log(gni_ppp) - math.log(100)) / (math.log(75000) - math.log(100))
    
    # 3. Calculate final HDI score using geometric mean
    hdi_score = (health_index * education_index * income_index) ** (1/3)
    
    # 4. Determine official tier
    if hdi_score < 0.550:
        tier = 'Low'
    elif hdi_score < 0.700:
        tier = 'Medium'
    elif hdi_score < 0.800:
        tier = 'High'
    else:
        tier = 'Very High'
        
    return hdi_score, tier

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/download')
def download():
    return send_file('hdi_dataset.csv', as_attachment=True)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Extract features from form
        life_expectancy = float(request.form['life_expectancy'])
        mean_years_schooling = float(request.form['mean_years_schooling'])
        expected_years_schooling = float(request.form['expected_years_schooling'])
        gni_per_capita = float(request.form['gni_per_capita'])

        # Calculate deterministic HDI
        hdi_score, prediction = calculate_hdi(
            life_expectancy, 
            mean_years_schooling, 
            expected_years_schooling, 
            gni_per_capita
        )

        return render_template('index.html', prediction=prediction, hdi_score=round(hdi_score, 3), form_data=request.form)

    except ValueError:
        return render_template('index.html', error="Invalid input. Please enter numerical values.")

if __name__ == '__main__':
    app.run(debug=True)
