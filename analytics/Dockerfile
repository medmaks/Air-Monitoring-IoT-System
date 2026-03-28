FROM python:3.11

WORKDIR /app

COPY analytics.py .

RUN pip install paho-mqtt influxdb-client

CMD ["python", "analytics.py"]