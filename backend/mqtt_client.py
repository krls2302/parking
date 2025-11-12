# backend/mqtt_client.py
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
TOPIC = "parqueadero/ingreso"

def on_message(client, userdata, msg):
    print(f"[MQTT] Mensaje recibido en {msg.topic}: {msg.payload.decode()}")

def start_mqtt():
    client = mqtt.Client()
    client.on_message = on_message
    client.connect(BROKER, 1883, 60)
    client.subscribe(TOPIC)
    print(f"Suscrito al topic: {TOPIC}")
    client.loop_start()

if __name__ == "__main__":
    start_mqtt()
