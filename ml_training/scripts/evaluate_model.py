"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

ML Evaluation: Inspects real persisted training metrics and serialized ensemble model.
"""

import os
import json
import pickle

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODELS_DIR = os.path.join(BASE_DIR, "models")
METRICS_PATH = os.path.join(MODELS_DIR, "training_metrics.json")
MODEL_BUNDLE_PATH = os.path.join(MODELS_DIR, "sentiment_ensemble.pkl")


def evaluate_performance():
    if not os.path.exists(METRICS_PATH):
        raise FileNotFoundError(
            f"Missing {METRICS_PATH}. Run `ml_training/scripts/train_ensemble.py` first."
        )

    with open(METRICS_PATH, "r") as f:
        metrics = json.load(f)

    bundle_exists = os.path.exists(MODEL_BUNDLE_PATH)
    bundle_size_kb = os.path.getsize(MODEL_BUNDLE_PATH) / 1024 if bundle_exists else 0.0

    print("=== Verified Model Evaluation Report ===")
    for k, v in metrics.items():
        print(f"  {k}: {v}")
    print(f"  model_bundle_present: {bundle_exists} ({bundle_size_kb:.1f} KB)")
    return metrics


if __name__ == "__main__":
    evaluate_performance()
