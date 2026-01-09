
FROM python:3.11-slim
RUN pip install --no-cache-dir numpy pandas scikit-learn requests mlflow boto3 minio
WORKDIR /work/pipeline
