import paho.mqtt.client as mqtt
from config import MQTT_BROKER, MQTT_PORT
import asyncio, json

_callbacks: list = []

def register_handler(fn):
    _callbacks.append(fn)

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        for fn in _callbacks:
            asyncio.run(fn(msg.topic, payload))
    except Exception as e:
        print(f"MQTT message error: {e}")

def start_listener(topics: list[str]):
    client = mqtt.Client()
    client.on_message = on_message
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    for topic in topics:
        client.subscribe(topic)
    client.loop_start()
    return client
