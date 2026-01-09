
FROM python:3.11-slim
RUN pip install --no-cache-dir kafka-python numpy
WORKDIR /app
COPY <<EOF /app/publish.py
import os, json, time
from kafka import KafkaProducer
import numpy as np
bootstrap=os.getenv("KAFKA_BOOTSTRAP","kafka:9092")
topic=os.getenv("KAFKA_TOPIC","features")
p=KafkaProducer(bootstrap_servers=bootstrap,value_serializer=lambda v: json.dumps(v).encode("utf-8"))
rng=np.random.default_rng(123)
d=6
while True:
    X=rng.normal(size=(1,d)).tolist()
    p.send(topic,{"X":X})
    p.flush()
    time.sleep(1)
EOF
CMD ["python","/app/publish.py"]
