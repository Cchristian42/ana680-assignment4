import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 1. Load data, drop rows with "?" and the ID column
df = pd.read_csv("data/Breast_Cancer_Data.csv", na_values="?").dropna()
X = df.iloc[:, 1:-1]   # 9 cell features
y = df.iloc[:, -1]     # 2 = benign, 4 = malignant

# 2. Same split as Assignment 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)

# 3. Scaler + tree in one package
model = make_pipeline(StandardScaler(), DecisionTreeClassifier(criterion="entropy", random_state=0))
model.fit(X_train, y_train)
print("Test accuracy:", accuracy_score(y_test, model.predict(X_test)))

# 4. Freeze it to a file
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)
print("Saved model.pkl")