import pika
import json

def send_rabbit_message(order: dict):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="rabbitmq")
    )

    channel = connection.channel()
    channel.queue_declare(queue="orders")

    channel.basic_publish(
        exchange="",
        routing_key="orders",
        body=json.dumps(order)
    )

    connection.close()