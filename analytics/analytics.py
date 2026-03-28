import json
import time
import paho.mqtt.client as mqtt
from influxdb_client import InfluxDBClient, Point

# чекати MQTT
while True:
    try:
        client = mqtt.Client()
        client.connect("mosquitto", 1883, 60)
        print("Connected to MQTT")
        break
    except:
        print("Waiting for MQTT...")
        time.sleep(5)

# чекати InfluxDB
while True:
    try:
        client_db = InfluxDBClient(
            url="http://influxdb:8086",
            token="my-token",
            org="iot"
        )
        write_api = client_db.write_api()
        print("Connected to InfluxDB")
        break
    except:
        print("Waiting for InfluxDB...")
        time.sleep(5)

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())

    print("Received:", data)

    point = (
        Point("city_air")
        .field("temperature", data["temperature"])
        .field("co2", data["co2"])
        .field("humidity", data["humidity"])
    )

    write_api.write(bucket="sensors", record=point)

client.subscribe("city/air")
client.on_message = on_message

client.loop_forever()