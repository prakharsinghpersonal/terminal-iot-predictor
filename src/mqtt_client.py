import time
import json
import random

class MQTTMockClient:
    def __init__(self, broker="localhost", port=1883):
        self.broker = broker
        self.port = port
        print(f"Connecting to MQTT Broker at {broker}:{port}...")

    def subscribe(self, topic):
        print(f"Subscribed to topic: {topic}")

    def listen(self, callback):
        print("Listening for sensor telemetry...")
        # Simulate incoming messages
        for _ in range(5):
            payload = {
                "sensor_id": "S-101",
                "vibration": random.uniform(40, 60),
                "temperature": random.uniform(70, 90),
                "pressure": random.uniform(28, 32),
                "timestamp": time.time()
            }
            callback(json.dumps(payload))
            time.sleep(1)

if __name__ == "__main__":
    client = MQTTMockClient()
    client.subscribe("terminal/sensors/crane-1")
    
    def on_message(msg):
        print(f"Received: {msg}")
        
    client.listen(on_message)
