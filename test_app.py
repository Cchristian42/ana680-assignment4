# Simple automated checks that GitHub Actions runs before every deploy (the "CI" part)
from app import app, FEATURES

client = app.test_client()

# Test 1: the home page loads
r = client.get("/")
assert r.status_code == 200, "Home page did not load"

# Test 2: all 1s should predict Benign
r = client.post("/predict", data={f: "1" for f in FEATURES})
assert b"Benign" in r.data, "Expected Benign for all 1s"

# Test 3: all 10s should predict Malignant
r = client.post("/predict", data={f: "10" for f in FEATURES})
assert b"Malignant" in r.data, "Expected Malignant for all 10s"

print("All tests passed")