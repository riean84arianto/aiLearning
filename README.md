
# AI Engineer End-to-End Docker Compose Env

## Prasyarat
- Docker & Docker Compose terpasang di host.
- Port yang digunakan: 5000 (MLflow), 9000/9001 (MinIO), 8888 (Jupyter), 8000 (Serving), 9092 (Kafka), 2181 (ZK), 7077/8081 (Spark).

## Cara Pakai

1. Build & start layanan dasar:

```bash
docker compose up -d postgres minio minio-init mlflow api-mock
```

2. Jalankan pipeline training:

```bash
docker compose up pipeline
```

3. Akses UI:
- MLflow: http://localhost:5000
- MinIO Console: http://localhost:9001
- Jupyter: http://localhost:8888 (token dari file .env)

4. Serving on-prem:

```bash
docker compose up -d serve
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"X":[[0.1,0.2,0.3,0.4,0.5,0.6],[0.9,0.1,0.2,0.3,0.4,0.5]]}'
```

5. Streaming AI:

```bash
docker compose up -d zookeeper kafka spark-master spark-worker
docker compose up -d streaming-job
docker compose up -d publisher
```

6. Cloud CLI:

```bash
docker compose --profile cloud up -d aws-cli gcloud-cli
```

7. Registry lokal:

```bash
docker compose up -d registry
```

## Catatan
- Model pertama akan diregistrasi sebagai versi 1 dengan nama `basic-classifier`. Layanan `serve` dan `streaming-job` memuat versi 1.
- MinIO berperan sebagai S3 lokal untuk artifact MLflow.
- Publisher mengirim data acak ke Kafka topik `features` setiap detik.

