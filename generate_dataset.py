import pandas as pd
import numpy as np
import math

np.random.seed(42)
num_samples = 500

# Function to determine HDI tier
def get_hdi_tier(le, mys, eys, gni_inr):
    gni_ppp = gni_inr / 23.0
    gni_ppp = max(100, min(gni_ppp, 75000))
    le = max(20, min(le, 85))
    mys = max(0, min(mys, 15))
    eys = max(0, min(eys, 18))
    
    health_index = (le - 20) / (85 - 20)
    education_index = ((mys / 15) + (eys / 18)) / 2
    income_index = (math.log(gni_ppp) - math.log(100)) / (math.log(75000) - math.log(100))
    
    score = (health_index * education_index * income_index) ** (1/3)
    
    if score < 0.550:
        return 'Low'
    elif score < 0.700:
        return 'Medium'
    elif score < 0.800:
        return 'High'
    else:
        return 'Very High'

# Generate synthetic data
life_expectancy = np.random.uniform(35, 85, num_samples)
mean_years_schooling = np.random.uniform(1, 15, num_samples)
expected_years_schooling = np.random.uniform(3, 18, num_samples)
gni_per_capita = np.random.uniform(200 * 23, 75000 * 23, num_samples)

data = {
    'Life_Expectancy': life_expectancy,
    'Mean_Years_of_Schooling': mean_years_schooling,
    'Expected_Years_of_Schooling': expected_years_schooling,
    'GNI_Per_Capita': gni_per_capita
}

df = pd.DataFrame(data)

# Add HDI Tier label
df['HDI_Tier'] = df.apply(lambda row: get_hdi_tier(row['Life_Expectancy'], 
                                                   row['Mean_Years_of_Schooling'], 
                                                   row['Expected_Years_of_Schooling'], 
                                                   row['GNI_Per_Capita']), axis=1)

# Ensure reasonable distribution
print(df['HDI_Tier'].value_counts())

df.to_csv('hdi_dataset.csv', index=False)
print("Dataset generated successfully as 'hdi_dataset.csv'")
