
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib
from pathlib import Path

csv_path = Path("data/StudentsPerformance.csv")
if not csv_path.exists():
    print("Place StudentsPerformance.csv inside data/")
    raise SystemExit(1)

df = pd.read_csv(csv_path)

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype("category").cat.codes

X = df.drop(columns=["math score"])
y = df["math score"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("MAE:", mean_absolute_error(y_test, pred))

Path("model").mkdir(exist_ok=True)
joblib.dump(model, "model/student_model.pkl")
print("Model saved.")
