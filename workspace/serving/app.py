
import os,mlflow
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI","http://mlflow:5000"))
model=mlflow.pyfunc.load_model("models:/basic-classifier/1")
class Item(BaseModel):
    X:list
@app.post("/predict")
def predict(item:Item):
    import numpy as np
    X=np.array(item.X)
    y=model.predict(X).tolist()
    return {"y":y}
