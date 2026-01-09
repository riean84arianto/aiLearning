
import os,requests,json,mlflow
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI","http://mlflow:5000"))
mlflow.set_experiment("pipeline-basic")
r=requests.get("http://api-mock:8080/data?n=500&d=6")
data=r.json()
X=np.array(data["X"])
y=np.array(data["y"])
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=7)
with mlflow.start_run() as run:
    clf=LogisticRegression(max_iter=500)
    clf.fit(X_train,y_train)
    y_pred=clf.predict(X_test)
    acc=accuracy_score(y_test,y_pred)
    mlflow.log_metric("accuracy",acc)
    mlflow.sklearn.log_model(clf,"model",registered_model_name="basic-classifier")
    with open("metrics.json","w") as f:
        json.dump({"accuracy":acc},f)
