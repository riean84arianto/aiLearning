
FROM python:3.11-slim
RUN apt-get update && apt-get install -y build-essential bash && rm -rf /var/lib/apt/lists/*
COPY workspace/requirements-dev.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
WORKDIR /work
EXPOSE 8888
CMD ["bash","-lc","jupyter lab --ip=0.0.0.0 --port=8888 --no-browser --NotebookApp.token=$JUPYTER_TOKEN"]
