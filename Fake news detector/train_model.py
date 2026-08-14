import os
import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


# -----------------------------
# 1. Load Dataset
# -----------------------------

DATASET_PATH = "dataset/news.csv"

df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully!")
print("Total records:", len(df))


# -----------------------------
# 2. Basic Cleaning
# -----------------------------

df = df.dropna(subset=["title", "text", "label"])

df["content"] = df["title"] + " " + df["text"]

df["label"] = df["label"].str.strip().str.lower()

# Fake = 0
# Real = 1

df["target"] = df["label"].map({
    "fake": 0,
    "real": 1
})

df = df.dropna(subset=["target"])

X = df["content"]
y = df["target"].astype(int)


# -----------------------------
# 3. Train/Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# -----------------------------
# 4. TF-IDF Vectorizer
# -----------------------------

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    max_features=10000,
    ngram_range=(1, 2)
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)


# -----------------------------
# 5. Train Model
# -----------------------------

model = LogisticRegression(
    max_iter=1000
)

model.fit(X_train_tfidf, y_train)


# -----------------------------
# 6. Evaluate Model
# -----------------------------

predictions = model.predict(X_test_tfidf)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        target_names=["Fake", "Real"],
        zero_division=0
    )
)


# -----------------------------
# 7. Save Model
# -----------------------------

os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/fake_news_model.pkl")
joblib.dump(vectorizer, "model/tfidf_vectorizer.pkl")

print("\nModel saved successfully!")
print("model/fake_news_model.pkl")
print("model/tfidf_vectorizer.pkl")