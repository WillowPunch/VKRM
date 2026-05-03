

def start_worker():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()

    channel.queue_declare(queue="test_logs")

    channel.basic_consume(
        queue="test_logs",
        on_message_callback=callback
    )

    print("Worker started...")
    channel.start_consuming()


if __name__ == "__main__":
    start_worker()