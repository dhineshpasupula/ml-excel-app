import pandas as pd
import joblib

# load trained model
model = joblib.load("model.pkl")

# open excel with missing values
df = pd.read_excel("missing.xlsx")

# find empty marks rows
missing_rows = df['Marks'].isnull()

# predict marks for those rows
df.loc[missing_rows, 'Marks'] = model.predict(df.loc[missing_rows, ['Age', 'StudyHours']])

# save new excel
df.to_excel("output.xlsx", index=False)

print("Excel filled! Check output.xlsx")