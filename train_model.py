"""
train_model.py
Run this ONCE to create model.pkl and vectorizer.pkl

    python train_model.py
"""
import os
import pickle
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

DATASET   = "IMDB Dataset.csv"
MODEL_OUT = "model.pkl"
VEC_OUT   = "vectorizer.pkl"


def train():
    print("=" * 50)
    print("AI Interview Analyzer — Model Trainer")
    print("=" * 50)

    if not os.path.exists(DATASET):
        print(f"\n❌ ERROR: '{DATASET}' not found in project root.")
        print("Make sure IMDB Dataset.csv is in the same folder as this file.")
        return

    print(f"\n📂 Loading dataset: {DATASET}")
    df = pd.read_csv(DATASET)

    # handle different column names
    text_col  = "review"    if "review"    in df.columns else df.columns[0]
    label_col = "sentiment" if "sentiment" in df.columns else df.columns[1]

    df = df[[text_col, label_col]].dropna()
    df.columns = ["text", "label"]

    print(f"✅ Loaded {len(df):,} rows")
    print(f"📊 Labels:\n{df['label'].value_counts().to_string()}\n")

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"], test_size=0.2, random_state=42
    )

    print("🔧 Vectorizing text...")
    vectorizer = TfidfVectorizer(
        max_features=15000,
        ngram_range=(1, 2),
        sublinear_tf=True
    )
    X_train_v = vectorizer.fit_transform(X_train)
    X_test_v  = vectorizer.transform(X_test)

    print("🧠 Training Logistic Regression...")
    # NOTE: do NOT pass multi_class — deprecated in sklearn 1.7+
    model = LogisticRegression(
        max_iter=1000,
        C=1.0,
        solver="lbfgs",
        random_state=42
    )
    model.fit(X_train_v, y_train)

    preds = model.predict(X_test_v)
    acc   = accuracy_score(y_test, preds)
    print(f"✅ Accuracy: {acc:.4f} ({acc*100:.2f}%)")

    with open(MODEL_OUT, "wb") as f:
        pickle.dump(model, f, protocol=4)
    with open(VEC_OUT, "wb") as f:
        pickle.dump(vectorizer, f, protocol=4)

    print(f"\n✅ Saved: {MODEL_OUT}")
    print(f"✅ Saved: {VEC_OUT}")
    print("\n🚀 Done! Now run:  streamlit run app.py")


if __name__ == "__main__":
    train()