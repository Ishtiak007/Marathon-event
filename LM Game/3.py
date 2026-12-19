from google.colab import files
uploaded = files.upload()



# ===== Supervised Q3: Classification Models and Feature Analysis =====

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay


# ---------- শুধু এই ২ লাইন বদলাবে ----------
CSV_FILE      = "breast_cancer.csv"     # teacher-এর file name (Dry_Bean.csv ইত্যাদি)
TARGET_COLUMN = "target"        # যে column predict করবে (Dry_Bean-এ "Class")
# --------------------------------------------


# 1) Load + inspect
df = pd.read_csv(CSV_FILE)
print("Shape:", df.shape)
print(df.head())
print(df.isnull().sum().sum(), "null |", df.duplicated().sum(), "duplicate")


# 2) Clean
df = df.drop_duplicates().dropna()
df = df.drop(columns=[c for c in ["Id", "id", "ID"] if c in df.columns])  # ID কাজে লাগে না


# 3) X আর y আলাদা
X = df.drop(columns=[TARGET_COLUMN])
y = df[TARGET_COLUMN]



# 4) Encode
X = pd.get_dummies(X, drop_first=True)      # text feature থাকলে -> number
le = LabelEncoder()
y_enc = le.fit_transform(y)                 # text/number target -> 0,1,2...
print("Classes:", list(le.classes_))


# 5) Split, তারপর scale (শুধু train-এ fit)
X_train, X_test, y_train, y_test = train_test_split(
    X, y_enc, test_size=0.2, stratify=y_enc, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s  = scaler.transform(X_test)


# 6) Model তিনটা
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree":       DecisionTreeClassifier(random_state=42),
    "Gaussian Naive Bayes": GaussianNB(),
}


fig, axes = plt.subplots(1, 3, figsize=(16, 4.5))
for ax, (name, model) in zip(axes, models.items()):
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    print(f"\n=== {name} === Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(classification_report(y_test, y_pred, target_names=[str(c) for c in le.classes_], zero_division=0))
    ConfusionMatrixDisplay.from_predictions(
        y_test, y_pred, display_labels=le.classes_, ax=ax, cmap="Blues", colorbar=False)
    ax.set_title(name)
    ax.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.show()


# 7) Feature Importance
dt = models["Decision Tree"]
lr = models["Logistic Regression"]
imp_dt = pd.Series(dt.feature_importances_, index=X.columns).sort_values()
imp_lr = pd.Series(np.abs(lr.coef_).mean(axis=0), index=X.columns).sort_values()


fig, axes = plt.subplots(1, 2, figsize=(14, 6))
imp_dt.plot(kind="barh", ax=axes[0], color="teal");      axes[0].set_title("Decision Tree - Feature Importance")
imp_lr.plot(kind="barh", ax=axes[1], color="darkorange"); axes[1].set_title("Logistic Regression - |Coefficient|")
plt.tight_layout()
plt.show()
