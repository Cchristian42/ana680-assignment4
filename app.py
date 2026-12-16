import pickle
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
model = pickle.load(open("model.pkl", "rb"))   # load the frozen chef once

FEATURES = ["Clump Thickness", "Uniformity of Cell Size", "Uniformity of Cell Shape",
            "Marginal Adhesion", "Single Epithelial Cell Size", "Bare Nuclei",
            "Bland Chromatin", "Normal Nucleoli", "Mitoses"]

@app.route("/")                        # home page: show the form
def home():
    return render_template("index.html", features=FEATURES)

@app.route("/predict", methods=["POST"])   # form submitted: predict
def predict():
    values = [float(request.form[f]) for f in FEATURES]
    row = pd.DataFrame([values], columns=FEATURES)
    result = model.predict(row)[0]
    label = "Malignant" if result == 4 else "Benign"
    return render_template("index.html", features=FEATURES, prediction=label)

if __name__ == "__main__":
    app.run(debug=True)