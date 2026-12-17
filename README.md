# ANA 680 Assignment 4 - Breast Cancer Flask App

A Flask web app that predicts whether a breast tumor is **Benign** or **Malignant** from nine cell measurements. It serves the best model from Assignment 2, a Decision Tree classifier (95.91% test accuracy), and is deployed to Render through a GitHub Actions CI/CD pipeline.

- **Live app:** https://ana680-assignment4.onrender.com
  (Render free tier: the first load after a quiet period can take about 50 seconds while the app wakes up.)
- **Repository:** https://github.com/Cchristian42/ana680-assignment4

## How it works

1. `train_model.py` loads the breast cancer data from `data/`, drops the ID column and rows with missing values (`?`), and splits it 75/25 (`random_state=0`).
2. It trains a scikit-learn `Pipeline` of `StandardScaler` + `DecisionTreeClassifier(criterion="entropy", random_state=0)` (test accuracy 0.9591) and saves it as `model.pkl`.
3. `app.py` loads `model.pkl` and serves two routes:
   - `/` shows a form for the nine features (each from 1 to 10)
   - `/predict` runs the model and shows **Malignant** (class 4) or **Benign**

Features: Clump Thickness, Uniformity of Cell Size, Uniformity of Cell Shape, Marginal Adhesion, Single Epithelial Cell Size, Bare Nuclei, Bland Chromatin, Normal Nucleoli, Mitoses.

## Project structure

```
.
├── .github/workflows/deploy.yml   # CI/CD: test job, then deploy job
├── data/                          # breast cancer dataset
├── templates/index.html           # input form and result
├── app.py                         # Flask app
├── train_model.py                 # trains and pickles the model
├── model.pkl                      # trained pipeline
├── test_app.py                    # automated tests run in CI
├── requirements.txt               # pinned packages
├── Procfile                       # web: gunicorn app:app
└── .python-version                # 3.11
```

## Run it locally (Windows)

```powershell
git clone https://github.com/Cchristian42/ana680-assignment4.git
cd ana680-assignment4
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000. All 1s should predict **Benign**; all 10s should predict **Malignant**.

On macOS or Linux, activate the environment with `source venv/bin/activate` instead.

To retrain the model: `python train_model.py` (this overwrites `model.pkl`).

To run the tests: `python test_app.py`

## CI/CD pipeline

The workflow `.github/workflows/deploy.yml` ("CI/CD to Render") runs on every push to `main`:

1. **test (CI):** installs `requirements.txt` on Python 3.11 and runs `test_app.py`, which checks that the home page loads and that the Benign and Malignant examples predict correctly.
2. **deploy (CD):** runs only if `test` passes (`needs: test`). It calls the Render deploy hook, which tells Render to pull the latest code and redeploy.

The deploy hook URL is stored as the repository secret `RENDER_DEPLOY_HOOK`, so it never appears in the code. Render's own auto-deploy is turned off, so a release only happens after the tests pass.

## Deployment platform

The assignment was written for Heroku. Per Dr. Smith's December 14 announcement allowing Render or another comparable platform, this app is deployed on Render's free tier. The CI/CD requirement is met with GitHub Actions as described above.
