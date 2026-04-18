import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# STEP 1: LOAD 60K DATASET

df = pd.read_csv(r"C:\Users\ACER\Downloads\africa_60k.csv", low_memory=False)

print("\n DATASET LOADED SUCCESSFULLY")
print("Total Records:", len(df))
print("Columns:", df.columns)

# =========================
# STEP 2: HANDLE MISSING VALUES
# =========================
num_cols = df.select_dtypes(include=["int64", "float64"]).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

cat_cols = df.select_dtypes(include=["object", "string"]).columns
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

print("\n Missing values handled")

# =========================
# STEP 3: CREATE TARGET COLUMN (Rain)
# =========================
df["Rain"] = df["prcp"].apply(lambda x: 1 if x > 0 else 0)

print("\n Target column Rain created")

# =========================
# STEP 4: DROP TIME COLUMN (if exists)
# =========================
if "time" in df.columns:
    df.drop("time", axis=1, inplace=True)

# =========================
# STEP 5: ENCODING
# =========================
df = pd.get_dummies(df, drop_first=True)

print("\n Encoding completed")

# =========================
# STEP 6: SPLIT FEATURES & TARGET
# =========================
X = df.drop(["Rain", "prcp"], axis=1)
y = df["Rain"]

X = X.replace([np.inf, -np.inf], np.nan)
X = X.fillna(0)

print("Total Features:", X.shape[1])

# =========================
# STEP 7: TRAIN TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =========================
# STEP 8: SCALING
# =========================
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print("\n Scaling Completed")

# ==========================================================
# MODEL 1: DECISION TREE
# ==========================================================
print("\n==============================")
print("DECISION TREE MODEL")
print("==============================")

dt_model = DecisionTreeClassifier(random_state=42)
dt_model.fit(X_train, y_train)

y_pred_dt = dt_model.predict(X_test)
dt_acc = accuracy_score(y_test, y_pred_dt)

print("Accuracy:", dt_acc)
print(confusion_matrix(y_test, y_pred_dt))
print(classification_report(y_test, y_pred_dt))

# ==========================================================
# MODEL 2: KNN
# ==========================================================
print("\n==============================")
print("KNN MODEL")
print("==============================")

knn_model = KNeighborsClassifier(n_neighbors=5)
knn_model.fit(X_train, y_train)

y_pred_knn = knn_model.predict(X_test)
knn_acc = accuracy_score(y_test, y_pred_knn)

print("Accuracy:", knn_acc)
print(confusion_matrix(y_test, y_pred_knn))
print(classification_report(y_test, y_pred_knn))

# ==========================================================
# MODEL 3: NAIVE BAYES
# ==========================================================
print("\n==============================")
print("NAIVE BAYES MODEL")
print("==============================")

nb_model = GaussianNB()
nb_model.fit(X_train, y_train)

y_pred_nb = nb_model.predict(X_test)
nb_acc = accuracy_score(y_test, y_pred_nb)

print("Accuracy:", nb_acc)
print(confusion_matrix(y_test, y_pred_nb))
print(classification_report(y_test, y_pred_nb))

# =========================
# MODEL COMPARISON
# =========================
print("\n==============================")
print("MODEL COMPARISON")
print("==============================")

print("Decision Tree Accuracy:", dt_acc)
print("KNN Accuracy:", knn_acc)
print("Naive Bayes Accuracy:", nb_acc)
# =========================
# BEST MODEL FINDING
# =========================
accuracies = {
    "Decision Tree": dt_acc,
    "KNN": knn_acc,
    "Naive Bayes": nb_acc
}

best_model = max(accuracies, key=accuracies.get)
best_accuracy = accuracies[best_model]

print("\n==============================")
print("BEST MODEL RESULT")
print("==============================")
print(" Best Model:", best_model)
print(" Best Accuracy:", best_accuracy)


# =========================
# VISUALIZATION 1: Rain Distribution
# =========================
plt.figure(figsize=(6,4))
plt.hist(y, bins=2)
plt.title("Rain vs No Rain Distribution")
plt.xlabel("0 = No Rain, 1 = Rain")
plt.ylabel("Count")

# =========================
# VISUALIZATION 2: Decision Tree Accuracy
# =========================
plt.figure(figsize=(5,4))
plt.bar(["Decision Tree"], [dt_acc*100])
plt.ylim(0, 100)
plt.title("Decision Tree Accuracy")
plt.ylabel("Accuracy (%)")
plt.text(0, dt_acc*100 + 1, f"{dt_acc*100:.2f}%", ha="center")

# =========================
# VISUALIZATION 3: KNN Accuracy
# =========================
plt.figure(figsize=(5,4))
plt.bar(["KNN"], [knn_acc*100])
plt.ylim(0, 100)
plt.title("KNN Accuracy")
plt.ylabel("Accuracy (%)")
plt.text(0, knn_acc*100 + 1, f"{knn_acc*100:.2f}%", ha="center")

# =========================
# VISUALIZATION 4: Naive Bayes Accuracy
# =========================
plt.figure(figsize=(5,4))
plt.bar(["Naive Bayes"], [nb_acc*100])
plt.ylim(0, 100)
plt.title("Naive Bayes Accuracy")
plt.ylabel("Accuracy (%)")
plt.text(0, nb_acc*100 + 1, f"{nb_acc*100:.2f}%", ha="center")


# =========================
# OVERALL ACCURACY BAR CHART
# =========================
models = list(accuracies.keys())
scores = list(accuracies.values())

plt.figure(figsize=(7,5))
plt.bar(models, scores)
plt.ylim(0, 1)
plt.title("Overall Model Accuracy Comparison")
plt.xlabel("Models")
plt.ylabel("Accuracy")

for i in range(len(models)):
    plt.text(i, scores[i] + 0.02, f"{scores[i]:.2f}", ha="center")

plt.show()

