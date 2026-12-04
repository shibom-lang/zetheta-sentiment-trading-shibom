"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

ML Training: Multi-Model Ensemble Trainer (LogisticRegression + RandomForest + XGBoost)
Trains directly on StockNet Financial Tweets (stocknet_financial_tweets.csv).
"""

import os
import re
import json
import pickle
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score, classification_report
from scipy.sparse import hstack, csr_matrix
import xgboost as xgb

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(BASE_DIR, "datasets", "stocknet_financial_tweets.csv")
MODELS_DIR = os.path.join(BASE_DIR, "models")


def clean_financial_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@[A-Za-z0-9_]+", "USER", text)
    text = re.sub(r"\$([A-Za-z]+)", r"TICKER_\1", text)
    text = re.sub(r"[^a-z0-9_\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def train_ensemble_classifier(sample_size: int = 40000):
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Corpus missing: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)
    dir_df = df[df["label"].isin(["bullish", "bearish"])].copy()
    dir_df["target"] = (dir_df["label"] == "bullish").astype(int)

    sample_df = dir_df.sample(n=min(sample_size, len(dir_df)), random_state=42).reset_index(drop=True)
    sample_df["clean_text"] = sample_df["text"].apply(clean_financial_text)

    X_train_df, X_test_df, y_train, y_test = train_test_split(
        sample_df, sample_df["target"].values, test_size=0.2, random_state=42, stratify=sample_df["target"]
    )

    tfidf = TfidfVectorizer(max_features=3000, ngram_range=(1, 2), min_df=3)
    X_train_text = tfidf.fit_transform(X_train_df["clean_text"])
    X_test_text = tfidf.transform(X_test_df["clean_text"])

    eng_cols = ["followers", "retweets", "favorites"]
    X_train_eng = csr_matrix(np.log1p(X_train_df[eng_cols].values))
    X_test_eng = csr_matrix(np.log1p(X_test_df[eng_cols].values))

    X_train = hstack([X_train_text, X_train_eng])
    X_test = hstack([X_test_text, X_test_eng])

    lr = LogisticRegression(max_iter=500, C=1.2)
    lr.fit(X_train, y_train)
    lr_probs = lr.predict_proba(X_test)[:, 1]

    rf = RandomForestClassifier(n_estimators=100, max_depth=12, n_jobs=-1, random_state=42)
    rf.fit(X_train, y_train)
    rf_probs = rf.predict_proba(X_test)[:, 1]

    xgb_clf = xgb.XGBClassifier(
        n_estimators=120, max_depth=6, learning_rate=0.1, eval_metric="logloss", n_jobs=-1, random_state=42
    )
    xgb_clf.fit(X_train, y_train)
    xgb_probs = xgb_clf.predict_proba(X_test)[:, 1]

    ens_probs = 0.40 * xgb_probs + 0.35 * lr_probs + 0.25 * rf_probs
    ens_preds = (ens_probs >= 0.50).astype(int)

    acc = float(accuracy_score(y_test, ens_preds))
    auc = float(roc_auc_score(y_test, ens_probs))

    print("=== Trained Multi-Model Sentiment Ensemble ===")
    print(classification_report(y_test, ens_preds, target_names=["Bearish", "Bullish"]))
    print(f"Out-of-sample Accuracy: {acc:.4f} | ROC-AUC: {auc:.4f}")

    os.makedirs(MODELS_DIR, exist_ok=True)
    with open(os.path.join(MODELS_DIR, "sentiment_ensemble.pkl"), "wb") as f:
        pickle.dump({"tfidf": tfidf, "lr": lr, "rf": rf, "xgb": xgb_clf}, f)
    with open(os.path.join(MODELS_DIR, "training_metrics.json"), "w") as f:
        json.dump(
            {
                "accuracy": round(acc, 4),
                "roc_auc": round(auc, 4),
                "train_samples": int(len(X_train_df)),
                "test_samples": int(len(X_test_df)),
                "tickers_covered": int(df["ticker"].nunique()),
            },
            f,
            indent=2,
        )
    print(f"Serialized models and metrics into {MODELS_DIR}")


if __name__ == "__main__":
    train_ensemble_classifier()
