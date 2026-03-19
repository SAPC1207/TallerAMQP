import pika
import os
import json
import time

RABBIT_HOST = os.environ.get("RABBIT_HOST", "localhost")
QUEUE = "sensor.alta"

time.sleep(12)

def callback(ch, method, properties, body):
    data = json.loads(body)
    temp = data["temperatura"]
    print(f"[ALTA] ALERTA ROJA - Temperatura ALTA recibida: {temp:.2f} C")

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host=RABBIT_HOST)
)
channel = connection.channel()
channel.queue_declare(queue=QUEUE, durable=True)
channel.basic_consume(queue=QUEUE, on_message_callback=callback, auto_ack=True)
print("[ALTA] Consumidor esperando mensajes de temperatura alta...")
channel.start_consuming()