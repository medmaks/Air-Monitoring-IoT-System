import time
import random
import json
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("mosquitto", 1883, 60)

while True:
    data = {
        "temperature": random.randint(15, 40),
        "co2": random.randint(300, 1000),
        "humidity": random.randint(30, 90)
    }

    client.publish("city/air", json.dumps(data))
    print("Sent:", data)

    time.sleep(2)
    print("SENDING:", data)