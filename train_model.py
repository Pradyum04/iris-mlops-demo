"""
Train a simple Iris species classifier and save it as model.pkl

Why Iris? It's the model almost every CS/IT student has already seen in an
ML course — so during the workshop, zero time is spent explaining the model
itself. All the attention goes where it belongs: the DevOps pipeline around it.

Run this ONCE, before the workshop (not live on stage):
    python train_model.py
"""

from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print(f"Model trained. Test accuracy: {accuracy:.2%}")

joblib.dump(model, "model.pkl")
print("Saved model.pkl \u2014 you're ready to build the API on top of this.")
