import pika
import json
import os

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")


def send_to_queue(data: dict):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()

    channel.queue_declare(queue="test_logs")

    channel.basic_publish(
        exchange="",
        routing_key="test_logs",
        body=json.dumps(data)
    )

    connection.close()