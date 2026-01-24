# train.py (simplified)
import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from src.features import extract_features

# Assume df = pd.DataFrame({"code": [...], "label": [0=ai,1=human]})
features_list = []
for code, label in zip(df["code"], df["label"]):
    feat = extract_features(code)
    feat["label"] = label
    features_list.append(feat)

df_features = pd.DataFrame(features_list)
X = df_features.drop("label", axis=1)
y = df_features["label"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = XGBClassifier(n_estimators=200, max_depth=6)
model.fit(X_train, y_train)

# Save
import pickle
with open("models/soul_model_v1.pkl", "wb") as f:
    pickle.dump(model, f)

print("Accuracy:", model.score(X_test, y_test))
