
FROM python:3.11-slim
RUN pip install --no-cache-dir fastapi uvicorn mlflow boto3 minio scikit-learn
WORKDIR /work/serving
