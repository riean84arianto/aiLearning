
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json,col
from pyspark.sql.types import StructType,ArrayType,DoubleType
import mlflow
mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI","http://mlflow:5000"))
model=mlflow.pyfunc.load_model("models:/basic-classifier/1")
spark=SparkSession.builder.appName("StreamingPredict").getOrCreate()
schema=StructType().add("X",ArrayType(ArrayType(DoubleType())))
df=spark.readStream.format("kafka").option("kafka.bootstrap.servers",os.getenv("KAFKA_BOOTSTRAP","kafka:9092")).option("subscribe","features").load()
val=df.selectExpr("CAST(value AS STRING)").select(from_json(col("value"),schema).alias("payload")).select(col("payload.X").alias("X"))
def run_batch(batch_df,epoch_id):
    rows=batch_df.collect()
    if not rows:
        return
    import numpy as np
    import json
    xs=[r.X for r in rows]
    y=model.predict(np.array(xs)).tolist()
    for i in range(len(y)):
        print(json.dumps({"y":y[i]}))
q=val.writeStream.foreachBatch(run_batch).start()
q.awaitTermination()
