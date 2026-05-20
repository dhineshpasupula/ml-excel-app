import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# load excel data
data = pd.read_excel("input.xlsx")

# input features
X = data[['Age', 'StudyHours']]

# output column
y = data['Marks']

# create model
model = LinearRegression()

# train model
model.fit(X, y)

# save trained model
joblib.dump(model, "model.pkl")

print("MODEL TRAINED SUCCESSFULLY")