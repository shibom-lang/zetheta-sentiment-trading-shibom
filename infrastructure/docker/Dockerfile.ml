# ML Service Dockerfile - ZeTheta Social Sentiment Trading Engine
# Reference: Training Guide Page 47-48
FROM pytorch/pytorch:2.2.1-cuda12.1-cudnn8-runtime

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir transformers scikit-learn pandas numpy

# Pre-download FinBERT transformer model
RUN python -c "from transformers import pipeline; pipeline('sentiment-analysis', model='ProsusAI/finbert')"

COPY ml_training/ ./ml_training/
COPY backend/ ./backend/

CMD ["python", "ml_training/scripts/evaluate_model.py"]
