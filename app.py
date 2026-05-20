from flask import Flask, request, send_file
import pandas as pd
import joblib

app = Flask(__name__)

# load trained model
model = joblib.load("model.pkl")

# homepage
@app.route('/')
def home():
    return '''
    <h2>Excel Auto Fill (ML)</h2>
    <p>Upload your Excel file with missing Marks</p>
    <form method="POST" action="/predict" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit" value="Upload and Fill">
    </form>
    '''

# prediction route
@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['file']

    df = pd.read_excel(file)

    # find empty marks
    missing_rows = df['Marks'].isnull()

    # predict
    df.loc[missing_rows, 'Marks'] = model.predict(
        df.loc[missing_rows, ['Age', 'StudyHours']]
    )

    output_file = "output.xlsx"
    df.to_excel(output_file, index=False)

    return send_file(output_file, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)