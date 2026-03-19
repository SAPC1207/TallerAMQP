import pika
import os
import json
import time

RABBIT_HOST = os.environ.get("RABBIT_HOST", "localhost")
QUEUE = "sensor.media"

time.sleep(12)

def callback(ch, method, properties, body):
    data = json.loads(body)
    temp = data["temperatura"]
    print(f"[MEDIA] AVISO - Temperatura MEDIA recibida: {temp:.2f} C")

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host=RABBIT_HOST)
)
channel = connection.channel()
channel.queue_declare(queue=QUEUE, durable=True)
channel.basic_consume(queue=QUEUE, on_message_callback=callback, auto_ack=True)
print("[MEDIA] Consumidor esperando mensajes de temperatura media...")
channel.start_consuming()