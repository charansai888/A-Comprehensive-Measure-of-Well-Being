import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

print("Loading dataset...")
df = pd.read_csv('hdi_dataset.csv')

print("Data Preprocessing and Label Encoding...")
# Separate features and target
X = df.drop('HDI_Tier', axis=1)
y = df['HDI_Tier']

# Label Encoding the target
le = LabelEncoder()
y_encoded = le.fit_transform(y)
# Save the label encoder to decode predictions later
joblib.dump(le, 'label_encoder.pkl')

# Scale the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
# Save the scaler
joblib.dump(scaler, 'scaler.pkl')

print("Dividing the Model into Train and Test Data...")
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_encoded, test_size=0.2, random_state=42)

print("Fitting the Model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")
print("Classification Report:\n", classification_report(y_test, y_pred))

print("Saving the Model...")
joblib.dump(model, 'model.pkl')
print("Model saved as 'model.pkl'.")
