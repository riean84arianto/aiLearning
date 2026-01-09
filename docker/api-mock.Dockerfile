
FROM python:3.11-slim
RUN pip install --no-cache-dir fastapi uvicorn numpy
WORKDIR /app
COPY <<EOF /app/main.py
from fastapi import FastAPI
import numpy as np
app = FastAPI()
@app.get("/data")
def data(n:int=200, d:int=4, seed:int=42):
    rng=np.random.default_rng(seed)
    X=rng.normal(size=(n,d)).tolist()
    y=(rng.random(n)>0.5).astype(int).tolist()
    return {"X":X,"y":y}
EOF
EXPOSE 8080
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8080"]
